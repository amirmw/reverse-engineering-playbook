# Phase 1: Boundary Mapping & Legacy Surface Inventory

Before opening a disassembler or decompiler on an undocumented Windows or enterprise binary, map all external I/O boundaries first:

1. **Filesystem & Config Surfaces:** `.ini`, local databases, temp artifacts, and report templates.
2. **Network & Protocol Boundaries:** Hardcoded endpoints, serialization formats, and binary framing headers.
3. **UI-to-Domain Seams:** Identify which calculations happen inside UI event handlers vs stored procedures or native DLLs.
4. **Invariants First:** Document precision constraints (fixed-point vs floating-point rounding), date/calendar rules, and character encodings before writing target-language modules.
