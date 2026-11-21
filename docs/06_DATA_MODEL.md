# Data Model
Core lineage: CorpusSnapshot → Document → ParsedUnit/Chunk → IndexManifest → RetrievalCandidate → ContextItem → Generation → Citation → MetricObservation. Labels are protected evaluation data and never indexed.

Every citation must resolve backward to a document/chunk and corpus version. Every run records corpus, question set, config, prompt/model and code versions.
