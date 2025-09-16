from typing import Dict, List
import trafilatura, requests, io
from PyPDF2 import PdfReader
from .config import settings

def _fetch_markdown(url: str, timeout: int) -> str:
    try:
        raw = trafilatura.fetch_url(url, timeout=timeout)
        text = trafilatura.extract(
            raw,
            include_tables=True,
            include_formatting=True,
            favor_recall=True
        ) if raw else None
        if text:
            return f"### Source: {url}\n\n{text}\n"
    except Exception:
        pass

    try:
        r = requests.get(url, timeout=timeout, stream=True, headers={"User-Agent": "nist-agentic-workflow/1.0"})
        r.raise_for_status()
        ct = r.headers.get("Content-Type", "")
        if "pdf" in ct.lower() or url.lower().endswith(".pdf"):
            b = io.BytesIO(r.content)
            reader = PdfReader(b)
            pages = []
            for page in reader.pages[:8]:
                try:
                    pages.append(page.extract_text() or "")
                except Exception:
                    pages.append("")
            text = "\n".join(p.strip() for p in pages if p).strip()
            if text:
                return f"### Source (PDF): {url}\n\n{text}\n"
    except Exception:
        pass

    return ""

def node_extract(state: Dict) -> Dict[str, str]:
    urls: List[str] = state.get("urls", []) or []
    parts = []
    for u in urls:
        try:
            md = _fetch_markdown(u, timeout=settings.timeout)
            if md:
                parts.append(md)
        except Exception:
            pass
    articles_md = "\n\n".join(parts).strip()
    return {"articles_md": articles_md}
