# Bubbled protocol — proposed

Status: DESIGN / NOT FROZEN / NOT EMPIRICALLY VALIDATED.

## A. Declare the bubble
For every assessment, record:
- identifier and version;
- claim under review;
- domain and intended use;
- assumptions and definitions;
- accessible evidence and interfaces;
- exclusions and known blind spots;
- tools, models, and inherited dependencies;
- author and timestamp.

## B. Produce a situated assessment
Use one of:
- PASS — supported within the declared scope and tested procedure;
- FAIL — a specified requirement is contradicted or not met;
- UNRESOLVED — evidence or reasoning is insufficient;
- NOT_TESTED — no relevant test was performed;
- NOT_APPLICABLE — the requirement does not apply, with reason.

A PASS must include its scope. Never promote it to a global claim.

## C. Compare bubbles
For each reviewer or checker, record:
- what evidence was independently accessed;
- which assumptions or tools are shared;
- what was independently derived versus copied;
- what the reviewer could not inspect;
- conflicts and unresolved differences.

Do not infer independence from different names or model vendors alone.

## D. Reconcile without erasure
Create a new synthesis record that:
- links every source record;
- preserves conflicting claims side by side;
- explains any adjudication rule;
- preserves minority and unresolved positions;
- records transformations and supersession;
- allows reconstruction of the pre-synthesis state.

## E. Report the boundary
Every report must include:
1. claim and scope;
2. evidence and method;
3. PASS/FAIL/UNRESOLVED/NOT_TESTED/NOT_APPLICABLE;
4. boundary and exclusions;
5. common-mode dependencies;
6. known blind spots;
7. unresolved challenges;
8. provenance links.

## F. Membrane language
Do not report that a system has “reached the membrane,” “left the foam,” or achieved an external view. Those are not operationally defined outcomes in this version.
