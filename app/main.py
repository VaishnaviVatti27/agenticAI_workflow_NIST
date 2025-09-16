from __future__ import annotations
import argparse
from .agents import run_once

def main():
    parser = argparse.ArgumentParser(description="Agentic AI Workflow for NIST SP 800 updates")
    parser.add_argument("--topic", type=str, default=None, help="Search topic")
    parser.add_argument("--publish", action="store_true", help="Publish summary to GitHub via PR")
    parser.add_argument("--out", type=str, default=None, help="Write summary markdown to this file path")
    args = parser.parse_args()

    result = run_once(topic=args.topic, publish=args.publish)
    summary = result.get("summary_markdown", "") or ""

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(summary)
        print("Saved:", args.out)
    else:
        print(summary)

    if result.get("pr_url"):
        print(f"\nPR created: {result['pr_url']}\n")

if __name__ == "__main__":
    main()
