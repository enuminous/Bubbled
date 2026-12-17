# Bubbled

**Situated verification. Bounded perspectives. Information-preserving return.**

Bubbled is a research and engineering project for reasoning about verification when every solver, checker, observer, model, institution, and measurement system is itself situated within a bounded representational domain.

Its starting image comes from A. Beth Jones's foam-and-membrane conception: there is no privileged checker standing outside all bubbles. A checker is another bubble, perhaps with wider contacts or a different boundary, but still situated. Distinct bubbles may compare and correct one another; the membrane names a deeper limit/convergence idea in which separation ceases while the histories carried back are not erased.

This repository develops the operational consequences without claiming to prove the metaphysical image.

## Core distinction

1. **Within-foam verification:** a claim is checked relative to explicit assumptions, definitions, interfaces, evidence, and accessible domain.
2. **Inter-bubble comparison:** distinct bounded perspectives are compared. Independence is relative; shared dependencies and common blind spots remain possible.
3. **Membrane / return:** a conceptual integration limit, not a super-checker, oracle, or currently operationally detectable state. Reconciliation must preserve recoverable records.

## Situated Verification Principle

> Every verification process operates within a bounded representational domain. Its conclusions are valid only relative to the declared assumptions, interfaces and evidence accessible within that domain. Increased local verification capability alone does not establish completeness beyond that boundary.

## Information-Preserving Return

> Reconciliation of distinct representations must preserve the provenance and recoverability of constituent records, including disagreements, failures and unresolved distinctions.

## Flat stack

This project deliberately keeps its initial implementation flat and inspectable:

- `bubbled.py` — small reference model and validation functions
- `schema.json` — machine-readable record schema
- `principles.md` — normative principles and definitions
- `model.md` — foam, bubble, boundary, contact, membrane vocabulary
- `protocol.md` — proposed verification and reconciliation protocol
- `tests/` — executable tests
- `examples/` — example ledger with conflicting situated claims

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
python bubbled.py validate examples/sample_ledger.json
```

## Epistemic status

Bubbled is a proposed research framework and reference implementation. The software can validate record structure and selected invariants; it cannot establish that a record is true, that all relevant bubbles have been represented, that a membrane state has been reached, or that a model has an external view of reality.

P vs NP remains an open mathematical problem. The foam metaphor is not a proof or a complexity-theoretic argument.

## Attribution

The foam/bubble/membrane conception and its ORION/TGS:ATE context originate with **A. Beth Jones**. This repository's operational principles, data model, reference code, and proposed tests are a technical development by **Matthew Chenoweth Wright / Monolithic LLC**, with AI assistance. No approval, authorship, endorsement, or adoption by Beth Jones is implied.

See [ATTRIBUTION.md](ATTRIBUTION.md) and [LIMITATIONS.md](LIMITATIONS.md).
