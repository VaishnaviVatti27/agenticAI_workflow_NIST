from typing import Dict
from .llm import complete

FILTER_PROMPT = '''You are a compliance analyst.
From the following markdown, KEEP ONLY content relevant to IT/software development orgs:
- secure SDLC, CI/CD, code review, SAST/DAST
- supply-chain security & SBOM
- cloud-native/DevOps, containers, IaC
- handling of CUI/PII in software systems
- mappings to NIST SP 800-53 / 800-171 / 800-218 (SSDF)
Return clean markdown. Omit unrelated sections. Keep source headings if useful.'''

def node_filter(state: Dict) -> Dict[str, str]:
    articles_md = state.get("articles_md", "") or ""
    if not articles_md:
        return {"filtered_md": ""}
    filtered_md = complete(FILTER_PROMPT, content=articles_md)
    return {"filtered_md": filtered_md or ""}
