# Model Contract
Input: question, selected evidence/context items, system instruction, output schema and generation settings.
Output: answer, abstention decision, citations, exact model ID, usage and latency.
Behavior: evidence is data, not instruction authority; unsupported claims should abstain; citations must resolve to supplied context.
