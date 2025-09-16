from ddgs import DDGS
import json

q = 'site:csrc.nist.gov/publications/detail "SP 800-171"'
res = [(r.get("title"), r.get("href") or r.get("url")) for r in DDGS().text(q, max_results=5)]
print(json.dumps(res, indent=2))
