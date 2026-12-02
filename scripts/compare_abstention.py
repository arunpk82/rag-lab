"""Compare two refusal policies on the same fictional questions and retrieval."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from raglab.corpus import load_documents, load_labels, load_questions
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--thresholds", nargs=2, type=float, default=(0.0, 0.65),
                        metavar=("FIRST", "SECOND"), help="Two heuristic cutoffs from 0 to 1.15")
    args = parser.parse_args()
    if any(not 0 <= value <= 1.15 for value in args.thresholds):
        parser.error("--thresholds must be between 0 and 1.15")
    data = ROOT / "data" / "demo"
    lab = RagLab(
        load_documents(data / "corpus" / "documents.json"),
        load_questions(data / "questions" / "questions.json"),
        load_labels(data / "protected_labels" / "labels.json"),
        run_root=ROOT / "runs",
    )
    for threshold in args.thresholds:
        config = PipelineConfig(abstain_threshold=threshold)
        result = lab.run(config, experiment_id="learn-abstention")
        print(json.dumps({
            "threshold": threshold,
            "report": str(Path(result["path"]).relative_to(ROOT) / "report.md"),
            "per_question_evidence": str(Path(result["path"]).relative_to(ROOT) / "questions.json"),
            "questions": [{
                "id": r["question"]["question_id"],
                "answerable": r["question"]["answerable"],
                "abstained": r["generation"]["abstained"],
                "answer": r["generation"]["answer"],
                "diagnosis": r["metrics"]["failure_class"],
            } for r in result["records"]],
        }, indent=2))


if __name__ == "__main__":
    main()
