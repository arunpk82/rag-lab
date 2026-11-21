"""Compare two refusal policies on the same fictional questions and retrieval."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from raglab.corpus import load_documents, load_labels, load_questions
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab


def main():
    data = ROOT / "data" / "demo"
    lab = RagLab(
        load_documents(data / "corpus" / "documents.json"),
        load_questions(data / "questions" / "questions.json"),
        load_labels(data / "protected_labels" / "labels.json"),
        run_root=ROOT / "runs",
    )
    for threshold in (0.0, 0.65):
        config = PipelineConfig(abstain_threshold=threshold)
        result = lab.run(config, experiment_id="learn-abstention")
        print(json.dumps({
            "threshold": threshold,
            "report": str(Path(result["path"]).relative_to(ROOT) / "report.md"),
            "questions": [{
                "id": r["question"]["question_id"],
                "answerable": r["question"]["answerable"],
                "abstained": r["generation"]["abstained"],
                "answer": r["generation"]["answer"],
            } for r in result["records"]],
        }, indent=2))


if __name__ == "__main__":
    main()
