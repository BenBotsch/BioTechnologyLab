"""Origin, permitted use and grouped splits of a dataset.

Parsing is strict. A manifest with a missing, unknown or unclear value is rejected, so data of
unknown origin stays blocked.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Collection, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from urllib.parse import urlsplit

RIGHTS_SCHEMA = "bio.rights@1"
DATASET_SCHEMA = "bio.dataset@1"

# The accepted units of each quantity. Nothing is converted.
UNITS: Mapping[str, frozenset[str]] = MappingProxyType(
    {
        "length": frozenset({"mm", "cm", "m"}),
        "area": frozenset({"mm2", "cm2", "m2"}),
        "pixel_scale": frozenset({"mm_per_px"}),
        "time": frozenset({"ms", "s", "d"}),
        "force": frozenset({"N", "kN"}),
    }
)

_SHA256 = re.compile(r"[0-9a-f]{64}")


class ManifestError(ValueError):
    """A manifest or the rights catalogue must not be used."""


class Sensitivity(StrEnum):
    """Data class of a dataset."""

    PUBLIC = "public"
    SYNTHETIC_REVIEWED = "synthetic-reviewed"
    RESTRICTED = "restricted"
    SENSITIVE = "sensitive"


class Use(StrEnum):
    """Purpose for which data may be used."""

    DEVELOPMENT = "development"
    REGRESSION = "regression"
    SEALED_EVALUATION = "sealed_evaluation"
    REDISTRIBUTION = "redistribution"


@dataclass(frozen=True)
class RightsEntry:
    """Terms under which data may be used."""

    id: str
    title: str
    allowed_uses: frozenset[Use]


@dataclass(frozen=True)
class DatasetManifest:
    """Identity, origin and permitted use of one dataset revision."""

    id: str
    revision: str
    sha256: str
    source_uri: str
    license_ref: str
    allowed_uses: frozenset[Use]
    sensitivity: Sensitivity
    group_key: str
    schema_rev: str
    units: Mapping[str, str]


@dataclass(frozen=True)
class SplitManifest:
    """Assignment of whole groups to partitions."""

    id: str
    dataset_digest: str
    method: str
    seed: int
    partitions: Mapping[str, tuple[str, ...]]
    exclusions: Mapping[str, str]
    digest: str


def parse_rights_catalog(data: object) -> Mapping[str, RightsEntry]:
    """Return the entries of a rights catalogue by their id."""
    record = _record(data, ("schema_rev", "rights"), "rights catalogue")
    if record["schema_rev"] != RIGHTS_SCHEMA:
        raise ManifestError(f"schema_rev: expected {RIGHTS_SCHEMA}")
    catalog: dict[str, RightsEntry] = {}
    for item in _items(record["rights"], "rights"):
        entry = _record(item, ("id", "title", "allowed_uses"), "rights entry")
        identifier = _text(entry["id"], "id")
        if identifier in catalog:
            raise ManifestError(f"rights: duplicate id {identifier}")
        title = _text(entry["title"], "title")
        catalog[identifier] = RightsEntry(identifier, title, _uses(entry["allowed_uses"]))
    return MappingProxyType(catalog)


def parse_dataset_manifest(data: object, catalog: Mapping[str, RightsEntry]) -> DatasetManifest:
    """Check a dataset manifest against the rights catalogue."""
    record = _record(data, DatasetManifest.__dataclass_fields__, "dataset manifest")
    if record["schema_rev"] != DATASET_SCHEMA:
        raise ManifestError(f"schema_rev: expected {DATASET_SCHEMA}")

    source_uri = _text(record["source_uri"], "source_uri")
    # A single letter before the colon is a Windows drive and not a scheme.
    if len(urlsplit(source_uri).scheme) < 2:
        raise ManifestError("source_uri: a URI with a scheme is required")

    license_ref = _text(record["license_ref"], "license_ref")
    if license_ref not in catalog:
        raise ManifestError(f"license_ref: {license_ref} is not in the rights catalogue")
    allowed_uses = _uses(record["allowed_uses"])
    if excess := allowed_uses - catalog[license_ref].allowed_uses:
        raise ManifestError(f"allowed_uses: {license_ref} does not permit {sorted(excess)}")

    try:
        sensitivity = Sensitivity(_text(record["sensitivity"], "sensitivity"))
    except ValueError as error:
        raise ManifestError(f"sensitivity: {error}") from error

    return DatasetManifest(
        id=_text(record["id"], "id"),
        revision=_text(record["revision"], "revision"),
        sha256=_sha256(record["sha256"], "sha256"),
        source_uri=source_uri,
        license_ref=license_ref,
        allowed_uses=allowed_uses,
        sensitivity=sensitivity,
        group_key=_text(record["group_key"], "group_key"),
        schema_rev=DATASET_SCHEMA,
        units=_units(record["units"]),
    )


def split_digest(data: Mapping[str, object]) -> str:
    """Return the digest of a split manifest, independent of the order of groups.

    The `digest` field itself is not part of the digest.
    """
    content = {key: value for key, value in data.items() if key != "digest"}
    partitions = content.get("partitions")
    if isinstance(partitions, Mapping):
        content["partitions"] = {
            name: sorted(groups, key=str) if isinstance(groups, list) else groups
            for name, groups in partitions.items()
        }
    canonical = json.dumps(content, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def parse_split_manifest(data: object, dataset: DatasetManifest) -> SplitManifest:
    """Check a split manifest of a dataset. No group may appear twice."""
    record = _record(data, SplitManifest.__dataclass_fields__, "split manifest")
    dataset_digest = _sha256(record["dataset_digest"], "dataset_digest")
    if dataset_digest != dataset.sha256:
        raise ManifestError("dataset_digest: the split belongs to another dataset")
    seed = record["seed"]
    if type(seed) is not int:
        raise ManifestError("seed: an integer is required")

    raw_partitions = _mapping(record["partitions"], "partitions")
    if not raw_partitions:
        raise ManifestError("partitions: at least one partition is required")
    assigned: dict[str, str] = {}
    partitions: dict[str, tuple[str, ...]] = {}
    for name, members in raw_partitions.items():
        groups = tuple(_text(group, "partitions") for group in _items(members, "partitions"))
        for group in groups:
            if group in assigned:
                raise ManifestError(f"partitions: {group} is in {assigned[group]} and {name}")
            assigned[group] = name
        partitions[_text(name, "partitions")] = groups

    exclusions = {
        _text(group, "exclusions"): _text(reason, "exclusions")
        for group, reason in _mapping(record["exclusions"], "exclusions").items()
    }
    if both := sorted(exclusions.keys() & assigned.keys()):
        raise ManifestError(f"exclusions: {both} are also assigned to a partition")

    digest = _sha256(record["digest"], "digest")
    if digest != split_digest(record):
        raise ManifestError("digest: does not match the content of the split")

    return SplitManifest(
        id=_text(record["id"], "id"),
        dataset_digest=dataset_digest,
        method=_text(record["method"], "method"),
        seed=seed,
        partitions=MappingProxyType(partitions),
        exclusions=MappingProxyType(exclusions),
        digest=digest,
    )


def _mapping(value: object, name: str) -> Mapping[str, object]:
    if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
        raise ManifestError(f"{name}: an object is required")
    return value


def _record(value: object, fields: Collection[str], name: str) -> Mapping[str, object]:
    record = _mapping(value, name)
    if missing := sorted(set(fields) - record.keys()):
        raise ManifestError(f"{name}: missing fields {missing}")
    if unknown := sorted(record.keys() - set(fields)):
        raise ManifestError(f"{name}: unknown fields {unknown}")
    return record


def _items(value: object, name: str) -> list[object]:
    if not isinstance(value, list) or not value:
        raise ManifestError(f"{name}: a non-empty list is required")
    return value


def _text(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ManifestError(f"{name}: a non-empty string is required")
    return value


def _sha256(value: object, name: str) -> str:
    if not isinstance(value, str) or not _SHA256.fullmatch(value):
        raise ManifestError(f"{name}: a lowercase SHA-256 hex digest is required")
    return value


def _uses(value: object) -> frozenset[Use]:
    items = _items(value, "allowed_uses")
    try:
        return frozenset(Use(_text(item, "allowed_uses")) for item in items)
    except ValueError as error:
        raise ManifestError(f"allowed_uses: {error}") from error


def _units(value: object) -> Mapping[str, str]:
    units: dict[str, str] = {}
    for quantity, unit in _mapping(value, "units").items():
        if not isinstance(unit, str) or unit not in UNITS.get(quantity, frozenset()):
            raise ManifestError(f"units: {unit!r} is not an accepted unit of {quantity!r}")
        units[quantity] = unit
    return MappingProxyType(units)
