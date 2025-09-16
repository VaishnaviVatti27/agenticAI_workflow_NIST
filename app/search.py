from typing import Dict, List
from ddgs import DDGS
from .config import settings

def node_search(state: Dict) -> Dict[str, List[str]]:
    topic = (state.get("topic") or settings.topic).strip()
    top_k = settings.top_k
    urls: List[str] = []
    with DDGS() as ddgs:
        for r in ddgs.text(topic, max_results=top_k, safesearch="off"):
            u = r.get("href") or r.get("url")
            if u and u not in urls:
                urls.append(u)
    return {"urls": urls}
