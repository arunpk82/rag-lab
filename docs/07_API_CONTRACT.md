# API Contract
Local FastAPI endpoints expose corpus, chunks, questions, presets and run execution. Stable conceptual interfaces are Parser.parse, Chunker.chunk, Indexer.build, Retriever.search, Reranker.rank, ContextBuilder.build, Generator.answer and Evaluator.evaluate. Experiment runs must not rely on hidden defaults.
