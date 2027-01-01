# Data card

## Datasets

The repository contains no dataset yet and imports none. Nothing has been measured.

## Rights catalogue

[`data/manifests/rights.json`](data/manifests/rights.json) lists the terms under which data may be used. A dataset manifest must name one of these entries in `license_ref` and may not claim a use that the entry does not permit.

| Entry | Data | Permitted uses |
|---|---|---|
| `synthetic-demo` | synthetic data created in this repository, [MIT](LICENSE) | development, regression, redistribution |

Synthetic demo data is never used for a sealed evaluation. External datasets get an entry only after their terms have been checked at the source.

## Data classes

| `sensitivity` | Meaning |
|---|---|
| `public` | published data |
| `synthetic-reviewed` | synthetic data that has been reviewed |
| `restricted` | use or distribution is limited |
| `sensitive` | needs protection, for example personal data or protected locations |

The class is recorded and validated. Rules for processing restricted and sensitive data are not implemented yet.

## Manifests

A dataset manifest (`bio.dataset@1`) states `id`, `revision`, `sha256`, `source_uri`, `license_ref`, `allowed_uses`, `sensitivity`, `group_key`, `schema_rev` and `units`. A split manifest states `id`, `dataset_digest`, `method`, `seed`, `partitions`, `exclusions` and `digest`. `partitions` maps a name to a list of group ids and `exclusions` maps a group id to a reason.

A manifest is rejected when a field is missing or unknown, when the schema revision is unknown, when the origin or license is unclear or when a unit does not belong to its quantity. A split is rejected when a group appears twice or when its digest does not match.

## Limits

The loader does not compare `sha256` with the data files and does not check that a source exists. It cannot tell whether samples were assigned to the right group.
