from typing import Dict, Optional

def node_publish(state: Dict) -> Dict[str, Optional[str]]:
    # Publishing optional; return None to satisfy the graph.
    return {"pr_url": None}
