from typing import Dict
from .llm import complete

SUMMARY_PROMPT = '''Create a one-page Markdown for engineering leadership.

## Latest NIST SP 800 updates (include dates/versions)
## Why it matters for software & DevOps
## Action checklist mapped to controls
- NIST 800-53 families
- NIST 800-171 requirements
- SSDF (800-218) tasks
## Citations
List source links as bullets. Keep concise and technical.'''

def node_summarize(state: Dict) -> Dict[str, str]:
    filtered_md = state.get("filtered_md", "") or ""
    if not filtered_md:
        return {"summary_markdown": "# NIST SP 800 Updates\n\n_No relevant content found._"}
    summary = complete(SUMMARY_PROMPT, content=filtered_md, max_tokens=1800)
    return {"summary_markdown": summary or ""}
