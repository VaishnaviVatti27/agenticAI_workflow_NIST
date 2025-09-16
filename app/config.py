# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # LLM
    llm_provider     = os.getenv("LLM_PROVIDER", "openai")
    openai_api_key   = os.getenv("OPENAI_API_KEY")
    openai_model     = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Search
    topic            = os.getenv("TOPIC", 'site:csrc.nist.gov "SP 800-171"')
    top_k            = int(os.getenv("TOP_K", "10"))
    timeout          = int(os.getenv("TIMEOUT", "20"))

    # GIT
    github_token       = os.getenv("GITHUB_TOKEN")                  
    github_repo        = os.getenv("GITHUB_REPO")                   
    github_base_branch = os.getenv("GITHUB_BASE_BRANCH", "main")
    github_docs_dir    = os.getenv("GITHUB_DOCS_DIR", "summaries")

settings = Settings()
