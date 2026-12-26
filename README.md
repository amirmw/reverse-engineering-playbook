# Reverse Engineering & Legacy Modernization Playbook

A structured engineering methodology for **decompiling legacy compiled systems, extracting exact business rules without domain drift, and rewriting them cleanly** into modern languages (`Go`, `Rust`, `Python`, `TypeScript`) and maintainable UIs.

```mermaid
flowchart LR
    A["Legacy Binary / Desktop App (Delphi, C++, Win32)"] --> B["Boundary & I/O Capture"]
    B --> C["Control-Flow & Schema Extraction"]
    C --> D["Golden Behavioral Test Vectors"]
    D --> E["Modern Clean-Room Rewrite (Go / Rust / Python / React)"]
    E --> F["100% Parity Verification Suite"]
```

## Core Principles

1. **Zero Business-Logic Loss:** Every edge case, rounding rule, validation invariant, and tax/ledger quirk inside legacy binaries is captured as deterministic golden test vectors *before* writing new code.
2. **Clean-Room Architecture:** Never translate spaghetti control flow line-for-line; isolate pure domain rules from UI and database adapters so the modernized rewrite gains performance, security isolation, and testability.
3. **Behavioral Parity Harness:** Automated regression tests run identical inputs through extracted specs and the new service until every edge case matches.

## Contents

- `guides/01-boundary-mapping.md` — Isolating file, registry, network, and database I/O boundaries before disassembly.
- `parity_harness.py` — Lightweight zero-dependency Python behavioral parity runner + unit test suite.

---

Authored by [**Amirhossein Shirmohammadi**](https://amirhosseinshirmohammadi.ir/projects/civa)
