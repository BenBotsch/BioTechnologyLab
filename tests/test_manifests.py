"""Rights catalogue, dataset manifests and split manifests."""

import json
from pathlib import Path
from typing import Any

import pytest

from biotechnologylab.adapters.local.manifests import (
    load_dataset_manifest,
    load_rights_catalog,
    load_split_manifest,
    read_json,
)
from biotechnologylab.domain.manifests import (
    DatasetManifest,
    ManifestError,
    Sensitivity,
    Use,
    parse_dataset_manifest,
    parse_rights_catalog,
    parse_split_manifest,
    split_digest,
)

ROOT = Path(__file__).resolve().parent.parent
CATALOG_FILE = ROOT / "data" / "manifests" / "rights.json"


def catalog_data() -> dict[str, Any]:
    return {
        "schema_rev": "bio.rights@1",
        "rights": [{"id": "own", "title": "Own data", "allowed_uses": ["development"]}],
    }


def dataset_data() -> dict[str, Any]:
    return {
        "id": "demo",
        "revision": "1",
        "sha256": "a" * 64,
        "source_uri": "repo:data/synthetic_fixtures/demo",
        "license_ref": "own",
        "allowed_uses": ["development"],
        "sensitivity": "synthetic-reviewed",
        "group_key": "plant_id",
        "schema_rev": "bio.dataset@1",
        "units": {"length": "mm", "pixel_scale": "mm_per_px"},
    }


def dataset(data: dict[str, Any] | None = None) -> DatasetManifest:
    return parse_dataset_manifest(data or dataset_data(), parse_rights_catalog(catalog_data()))


def split_data(**changes: Any) -> dict[str, Any]:
    data: dict[str, Any] = {
        "id": "demo-split",
        "dataset_digest": "a" * 64,
        "method": "grouped",
        "seed": 17,
        "partitions": {"train": ["plant-01", "plant-02"], "test": ["plant-03"]},
        "exclusions": {"plant-04": "blurred"},
    }
    data.update(changes)
    return data | {"digest": split_digest(data)}


def test_valid_manifests_are_accepted() -> None:
    manifest = dataset()
    assert manifest.sensitivity is Sensitivity.SYNTHETIC_REVIEWED
    assert manifest.allowed_uses == {Use.DEVELOPMENT}
    split = parse_split_manifest(split_data(), manifest)
    assert split.partitions["train"] == ("plant-01", "plant-02")
    assert split.exclusions == {"plant-04": "blurred"}


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("source_uri", ""),
        ("source_uri", "unknown"),
        ("source_uri", "C:/data/leaves"),
        ("source_uri", None),
        ("license_ref", "not-in-catalogue"),
        ("allowed_uses", []),
        ("allowed_uses", ["sealed_evaluation"]),
        ("sensitivity", "unknown"),
    ],
)
def test_unknown_origin_is_blocked(field: str, value: object) -> None:
    with pytest.raises(ManifestError, match=field):
        dataset(dataset_data() | {field: value})


@pytest.mark.parametrize("field", sorted(dataset_data()))
def test_missing_field_is_rejected(field: str) -> None:
    data = dataset_data()
    del data[field]
    with pytest.raises(ManifestError, match=field):
        dataset(data)


@pytest.mark.parametrize(
    "changes",
    [
        {"consent_ref": "x"},
        {"schema_rev": "bio.dataset@2"},
    ],
)
def test_unknown_required_field_is_rejected(changes: dict[str, str]) -> None:
    with pytest.raises(ManifestError):
        dataset(dataset_data() | changes)


@pytest.mark.parametrize(
    "units",
    [
        {"length": "inch"},
        {"length": "mm2"},
        {"brightness": "mm"},
        {"length": 1},
        ["mm"],
    ],
)
def test_incompatible_unit_is_rejected(units: object) -> None:
    with pytest.raises(ManifestError, match="units"):
        dataset(dataset_data() | {"units": units})


def test_dataset_without_quantities_states_empty_units() -> None:
    assert dataset(dataset_data() | {"units": {}}).units == {}


@pytest.mark.parametrize("digest", ["", "A" * 64, "a" * 63])
def test_malformed_dataset_digest_is_rejected(digest: str) -> None:
    with pytest.raises(ManifestError, match="sha256"):
        dataset(dataset_data() | {"sha256": digest})


@pytest.mark.parametrize(
    "changes",
    [
        {"partitions": {"train": ["plant-01"], "test": ["plant-01"]}},
        {"partitions": {"train": ["plant-01", "plant-01"]}},
        {"exclusions": {"plant-03": "blurred"}},
    ],
)
def test_overlapping_group_blocks_split(changes: dict[str, Any]) -> None:
    with pytest.raises(ManifestError, match="plant-0"):
        parse_split_manifest(split_data(**changes), dataset())


@pytest.mark.parametrize(
    "changes",
    [
        {"partitions": {}},
        {"partitions": {"train": []}},
        {"partitions": {"train": [""]}},
        {"seed": True},
        {"exclusions": {"plant-04": ""}},
        {"dataset_digest": "b" * 64},
        {"note": "x"},
    ],
)
def test_invalid_split_is_rejected(changes: dict[str, Any]) -> None:
    with pytest.raises(ManifestError):
        parse_split_manifest(split_data(**changes), dataset())


def test_changed_split_no_longer_matches_its_digest() -> None:
    data = split_data()
    data["partitions"]["test"] = ["plant-05"]
    with pytest.raises(ManifestError, match="digest"):
        parse_split_manifest(data, dataset())


def test_split_digest_ignores_group_order() -> None:
    reordered = {"train": ["plant-02", "plant-01"], "test": ["plant-03"]}
    assert split_data(partitions=reordered)["digest"] == split_data()["digest"]


@pytest.mark.parametrize(
    "changes",
    [
        {"schema_rev": "bio.rights@2"},
        {"rights": []},
        {"rights": catalog_data()["rights"] * 2},
        {"rights": [{"id": "own", "title": "Own data", "allowed_uses": ["anything"]}]},
    ],
)
def test_invalid_rights_catalog_is_rejected(changes: dict[str, Any]) -> None:
    with pytest.raises(ManifestError):
        parse_rights_catalog(catalog_data() | changes)


@pytest.mark.parametrize(
    "content",
    [b"{", b"\xff", b'{"train": 1, "train": 2}'],
    ids=["truncated", "not-utf-8", "duplicate-key"],
)
def test_unreadable_file_is_rejected(tmp_path: Path, content: bytes) -> None:
    path = tmp_path / "manifest.json"
    path.write_bytes(content)
    with pytest.raises(ManifestError):
        read_json(path)


def test_manifests_load_from_files(tmp_path: Path) -> None:
    files = {"rights": catalog_data(), "dataset": dataset_data(), "split": split_data()}
    for name, data in files.items():
        (tmp_path / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")
    catalog = load_rights_catalog(tmp_path / "rights.json")
    manifest = load_dataset_manifest(tmp_path / "dataset.json", catalog)
    assert load_split_manifest(tmp_path / "split.json", manifest).id == "demo-split"


def test_committed_rights_catalog_keeps_synthetic_demo_out_of_sealed_evaluation() -> None:
    uses = load_rights_catalog(CATALOG_FILE)["synthetic-demo"].allowed_uses
    assert Use.DEVELOPMENT in uses
    assert Use.SEALED_EVALUATION not in uses
