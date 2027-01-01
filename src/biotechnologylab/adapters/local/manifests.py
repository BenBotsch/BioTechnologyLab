"""Read the rights catalogue and manifests from local JSON files."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path

from biotechnologylab.domain.manifests import (
    DatasetManifest,
    ManifestError,
    RightsEntry,
    SplitManifest,
    parse_dataset_manifest,
    parse_rights_catalog,
    parse_split_manifest,
)


def _reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    # The json module would silently keep the last value, for example of a repeated partition.
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ManifestError("duplicate key in a JSON object")
    return result


def read_json(path: Path) -> object:
    """Return the content of a UTF-8 JSON file.

    Raises:
        ManifestError: The file is not valid UTF-8 JSON or repeats a key.
        OSError: The file cannot be read.
    """
    try:
        text = path.read_text(encoding="utf-8")
        return json.loads(text, object_pairs_hook=_reject_duplicate_keys)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ManifestError(f"{path.name}: {error}") from error


def load_rights_catalog(path: Path) -> Mapping[str, RightsEntry]:
    """Load the rights catalogue."""
    return parse_rights_catalog(read_json(path))


def load_dataset_manifest(path: Path, catalog: Mapping[str, RightsEntry]) -> DatasetManifest:
    """Load a dataset manifest and check it against the rights catalogue."""
    return parse_dataset_manifest(read_json(path), catalog)


def load_split_manifest(path: Path, dataset: DatasetManifest) -> SplitManifest:
    """Load a split manifest of a dataset."""
    return parse_split_manifest(read_json(path), dataset)
