<div align="center">

# BioTechnologyLab

**Reproducible computational biotechnology benchmarks for plant phenotyping, biological imaging, biodiversity, biobased materials and scientific evidence assessment.**

[![CI](https://github.com/BenBotsch/BioTechnologyLab/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/BenBotsch/BioTechnologyLab/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776ab?logo=python&logoColor=white)
![Status: project skeleton](https://img.shields.io/badge/status-project_skeleton-4b5563)
![CI on Ubuntu and Windows](https://img.shields.io/badge/CI-Ubuntu_%7C_Windows-4b5563)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[Results](#results) · [Limits](#limits) · [Documentation](docs/README.md) · [Portfolio](https://portfolio.bennybotsch.workers.dev/en/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/banner-dark.svg">
  <img alt="The five planned steps of a measurement, from recording images, sound or series to measuring with stated conditions, comparing against a baseline, reporting limits and sources and releasing a reviewed version" src="docs/readme/banner.svg">
</picture>

</div>

**Central question:** How reliable are biological measurements when recording conditions, data basis
or evaluation standard change?

> **Status.** Early foundation. The package validates a rights catalogue, dataset manifests and split
> manifests as described in the [data card](DATA_CARD.md). It has no datasets or measured results yet.
> All example values in the documentation are constructed.

## Contents

- [Overview](#overview)
- [How it works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [Results](#results)
- [Limits](#limits)
- [Project layout](#project-layout)
- [Development](#development)
- [License](#license)

## Overview

The plan sets these rules for the evaluation.

- **No invented values.** A value is published only with a reproducible command and a result file, and
  everything else is marked as unmeasured.
- **Criteria first.** Hypothesis, exclusions, minimum improvement, primary metric and maximum
  acceptable harm are fixed before the first result.
- **Independent units.** Comparisons resample plants, specimens, recordings, test series or study
  families, and not single images or tiles.
- **Failures stay counted.** Planned cases stay in the denominator, and technical failures, abstention
  and wrong answers are reported separately.

| Field | Planned work | Epics |
|---|---|---|
| Project basis | Package, planning files and checks | BIO-00 |
| Plant phenotyping | Leaf segmentation and counting, time series and 3D point clouds | BIO-01, BIO-02 |
| Imaging, biodiversity and environment | Wood textures and microscopy, wildlife and bioacoustics, water monitoring | BIO-03 to BIO-05 |
| Biobased materials | Material test series and transferability, life cycle comparison | BIO-06, BIO-07 |
| Scientific evidence | Controversies and evidence graph, study metadata and replication audit | BIO-08, BIO-09 |
| Shared work | Vision functions, platform and interface, benchmarking and updates, operation and security | BIO-10 to BIO-13 |

| Part | Where |
|---|---|
| Package, so far with manifest validation | `src/biotechnologylab/` |
| Tests of import boundaries, wheel and planning files | `tests/` |
| Research and implementation guide (German) | [docs/BLUEPRINT.md](docs/BLUEPRINT.md) |
| Study design and statistics (German) | [docs/research/benchmarking.md](docs/research/benchmarking.md) |
| Architecture and decisions (German) | [docs/architecture/overview.md](docs/architecture/overview.md) and [docs/adr](docs/adr/README.md) |

## How it works

### Planned architecture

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

The package is a modular monolith under `src/biotechnologylab/`. Modules are added when a feature
implements them. The inner layers `domain`, `ports` and `application` import the standard library and
inner layers only, and `tests/test_import_boundaries.py` enforces this.

### Planned comparison

A comparison is meant to run in this order, as the
[benchmarking chapter](docs/research/benchmarking.md) describes.

```mermaid
flowchart TD
    H["Freeze hypothesis and budget"] --> D["Check data rights and groups"]
    D --> V["Train and develop"]
    V --> K["Fix candidate and threshold"]
    K --> T["Sealed test with baseline"]
    T --> P["Paired comparison and error analysis"]
    P --> G{"Criteria met?"}
    G -->|yes| R["Review and versioned report"]
    G -->|no| N["Document the negative result"]
    N --> H
```

### Planned first study

The study `bio-leaf-001` compares strategies for counting visible leaves. It is not implemented. Its
identifiers are proposals, and the data, licences and revisions are still to be resolved.

| Strategy | Idea |
|---|---|
| `exg_components` | Excess green index, threshold and connected components |
| `watershed` | Distance transform and marker-based watershed |
| `unet_watershed` | U-Net mask followed by watershed |

The strategies are to run with the seeds 17, 29 and 43 on a development partition grouped by plant,
without network access and without human clicks. Tests with a known camera, a new camera and a new
species are planned as well. The primary metric is the count error per plant. It is averaged over the
images of each plant first and then over the plants, so a plant with many images does not weigh more.

$$\mathrm{MAE}_{plant}=\frac{1}{N}\sum_{i=1}^{N}\frac{1}{T_i}\sum_{t=1}^{T_i}|\hat c_{it}-c_{it}|$$

Here $N$ is the number of plants, $T_i$ the number of images of plant $i$, $\hat c_{it}$ the
predicted count and $c_{it}$ the reference count.

## Installation

Python 3.12 or 3.13 and [uv](https://docs.astral.sh/uv/) are required.

```sh
git clone https://github.com/BenBotsch/BioTechnologyLab.git
cd BioTechnologyLab
uv sync --locked
```

## Usage

There is no function for biological data yet. The package validates manifests, and its checks run.

**Version.**

```sh
uv run python -c "import biotechnologylab; print(biotechnologylab.__version__)"
```

```text
0.1.0
```

**Tests.** They check the import boundaries of the inner layers, that the built wheel installs without
the source tree and that the planning files are consistent.

```sh
uv run pytest
```

## Results

There are no datasets or measured results yet. A value is published only with a reproducible
command and a result file.

| Quantity of the planned study `bio-leaf-001` | Value |
|---|---|
| Count error per plant (primary, lower is better) | not measured |
| Foreground IoU | not measured |
| Signed count bias | not measured |
| Coverage of the planned cases | not measured |
| Peak GPU memory | not measured |

### Why area and count are reported separately

The [plant vision chapter](docs/research/plantvision.md) of the guide contains a small example with
invented masks. It is not a measurement. The reference holds two leaves of two pixels each, and the
prediction merges them into one.

```text
reference    prediction
  A A           X X
  B B           X X
```

| Quantity | Value in the example |
|---|---|
| Foreground IoU | 1.0 |
| Count error | −1 |
| Projected area at 0.2 mm by 0.25 mm per pixel | 0.2 mm² |

The foreground overlap is perfect although one leaf is missing. The demo code in the chapter prints
these three values.

## Limits

The example values in the documentation are constructed and say nothing about plants, materials or
literature. Published results of other groups are not measurements of this project. A projected leaf
area is neither the leaf surface nor the biomass, and a green area is no evidence of biological
health. No total score across domains offsets one kind of error against another.

The repository contains no dataset. Access and redistribution rights are to be documented before any
data enters a release.

## Project layout

```text
src/biotechnologylab/  package, so far with manifest validation
tests/                 import boundaries, wheel and planning checks
scripts/               planning check
docs/                  guide, research, architecture, decisions, planning and this README's banner
```

## Development

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
uv run python scripts/validate_planning.py
```

The CI runs these checks with Python 3.12 on Ubuntu and Windows and also audits the locked
dependencies. Work happens on `develop`, and `main` receives releases. The planning documents are
written in German. Start with the [documentation index](docs/README.md) or the
[backlog](docs/planning/backlog.md) with 14 epics and 93 features. Decisions are recorded in
[docs/adr](docs/adr/README.md) and changes in the [changelog](CHANGELOG.md). Contracts, benchmark
rules and the roadmap across all repositories live in
[ResearchKit](https://github.com/BenBotsch/ResearchKit). Rules for contributors and coding agents are
in [AGENTS.md](AGENTS.md), [SECURITY.md](SECURITY.md) explains how to report a vulnerability and
[CITATION.cff](CITATION.cff) describes how to cite the project.

## License

The code is available under the [MIT license](LICENSE). Datasets, models and papers keep their own
terms.
