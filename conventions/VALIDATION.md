# Validation and conformance

Status: proposed under conventions 0.1.0-draft.

VAL-001. Define expected checks, fixtures, effective semantics, positive and negative cases, and acceptance criteria before asserting conformance. Record coverage gaps and distinguish planned, executed and independently verified tests.

VAL-002. Evidence MUST identify subject revision, actual input identities and digests where relevant, tool versions, configuration, environment, executed checks and outcomes. Preserve reproducible instructions and appropriate restricted access to evidence.

VAL-003. Missing, skipped, unsupported, inconclusive and infrastructure-failed checks are not passes. Distinguish semantic mismatch from execution failure; report partial scope explicitly. Do not infer implementation conformance from specification review or schema validation.

VAL-004. Advisory results from contributor-controlled contexts MUST NOT be treated as authoritative without independent verification. Authoritative results require a separately authorized trust context, approved immutable verifier identity, verified subject and input identities, and evidence acceptance outside the subject's control.

VAL-005. Shared verification tooling realizes approved policy; it does not create policy. Projects own domain requirements and acceptance semantics. Integration contracts SHOULD pin versions and explicitly state capability and evidence limits. Deployment, runner access, trust separation and dependency approvals remain governed by applicable security decisions; no infrastructure access is authorized here.

VAL-006. Validate remedies with targeted regression and negative tests. Report exact scope and residual uncertainty; do not generalize finite test evidence into a formal proof.
