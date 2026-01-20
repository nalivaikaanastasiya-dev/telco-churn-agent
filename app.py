# app.py

import argparse
from src.agent import DataAnalysisAgent


def main():
    parser = argparse.ArgumentParser(
        description="Autonomous Data Analysis Agent for Customer Churn"
    )

    parser.add_argument(
        "--data-path",
        type=str,
        required=True,
        help="Path to CSV dataset"
    )

    parser.add_argument(
        "--question",
        type=str,
        required=True,
        help="Business question to analyze"
    )

    parser.add_argument(
        "--show-evidence",
        action="store_true",
        help="Print structured evidence used by the agent"
    )

    args = parser.parse_args()

    agent = DataAnalysisAgent(data_path=args.data_path)

    print("\nRunning data analysis agent...\n")

    result = agent.run(question=args.question)

    print("=== AGENT ANSWER ===\n")
    print(result["answer"])

    if args.show_evidence:
        print("\n=== STRUCTURED EVIDENCE ===\n")
        for section, content in result["evidence"].items():
            print(f"\n[{section.upper()}]")
            print(content)


if __name__ == "__main__":
    main()
