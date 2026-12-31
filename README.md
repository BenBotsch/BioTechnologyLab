# BioTechnologyLab

Reproducible computational biotechnology benchmarks for plant phenotyping, biological imaging, biodiversity, biobased materials and scientific evidence assessment.

**Central question:** How reliable are biological measurements when recording conditions, data basis or evaluation standard change?

**Status:** project skeleton. The package installs and its checks run, but it has no functions, data or measured results yet. All example values in the documentation are constructed.

## Setup

Python 3.12 or 3.13 and [uv](https://docs.astral.sh/uv/) are required.

```sh
uv sync --locked
uv run pytest
```

## Checks

The CI runs these checks on Ubuntu and Windows and also audits the locked dependencies.

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
uv run python scripts/validate_planning.py
```

## Planned architecture

```mermaid
flowchart TD
    A["Web and CLI"] --> B["Use cases"]
    B --> C["Measurement and evaluation"]
    B --> D["Studies and evidence"]
    C --> E["Domain ports"]
    D --> E
    F["File and model adapters"] --> E
    G["ResearchKit"] --> H["Comparison and report"]
    C --> H
    D --> H
    H --> I["Review and versioned release"]
```

The package is a modular monolith under `src/biotechnologylab/`. Modules are added when a feature implements them.

## Documentation

The planning documents are written in German. Start with the [documentation index](docs/README.md) or the [backlog](docs/planning/backlog.md). Decisions are recorded in [docs/adr](docs/adr/README.md) and changes in the [changelog](CHANGELOG.md).

## License

[MIT](LICENSE)
