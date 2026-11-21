# Threat Model
Trust boundary: retrieved content is untrusted data, never instruction authority.
Threats: indirect prompt injection, misleading/poisoned documents, stale/deleted evidence leakage, benchmark leakage, system prompt leakage, supply-chain/model drift, cost/latency exhaustion, sensitive information disclosure. Controls include label/index separation, versioned corpus/index/cache namespaces, strict prompt boundary, attack fixtures, dependency pinning, run budgets, provenance and source metadata.
