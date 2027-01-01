# ADR-005: Units in the dataset manifest

Status: accepted. Date: 2027-01-01.

## Context

BIO-00-02 requires that incompatible units block an import. The `DatasetManifest` of the [data contracts](../architecture/data-contracts.md) has no field that states a unit.

## Decision

The manifest has an additional required field `units`. It maps a quantity to its unit, for example `{"length": "mm"}`, and is empty for data without physical quantities. An unknown quantity or a unit that does not belong to the quantity blocks the import. Nothing is converted.

## Consequences

The manifest differs from the guide by one field. A new quantity or unit needs an entry in `biotechnologylab.domain.manifests.UNITS`. The check covers the declared units only and does not inspect the data files.
