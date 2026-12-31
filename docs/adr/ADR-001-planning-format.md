# ADR-001: Planning files, traceability and additional epics

Status: accepted. Date: 2026-12-31.

## Context

The guide in [BLUEPRINT.md](../BLUEPRINT.md) names eleven work packages and one first issue. It describes further topics for which it names no work package.

## Decision

The planning uses the file format of ResearchKit with a backlog, one file per epic and one file per feature. The epics BIO-11 to BIO-13 cover the platform and its interface, benchmarking, and operations and security. A [traceability table](../planning/traceability.md) maps the lines of the guide to features. `scripts/validate_planning.py` checks the files.

The priorities of BIO-11 to BIO-13 are a proposal, because the priority order of the guide does not include these epics.

## Consequences

Status and dependencies are recorded in two places, the feature file and the backlog, and the check reports differences. The guide stays unchanged, so later decisions are recorded here and in the planning files.
