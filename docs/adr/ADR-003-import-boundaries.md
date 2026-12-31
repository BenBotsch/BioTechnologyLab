# ADR-003: Import boundaries of the inner layers

Status: proposed. Date: 2026-12-31.

## Context

The [architecture overview](../architecture/overview.md) describes a modular monolith. Domain code must stay free of provider SDKs.

## Decision

The package has the layers `domain`, `ports`, `application`, `adapters` and `bootstrap`. The first three import the standard library and inner layers only. `adapters` and `bootstrap` are not restricted. `tests/test_import_boundaries.py` enforces the rule and fails when a layer is unknown.

## Consequences

A new layer needs an entry in the test. The test reads `import` statements and does not detect dynamic loading. None of these layers contains code yet.
