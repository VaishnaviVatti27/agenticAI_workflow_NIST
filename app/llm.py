from typing import Optional
from .config import settings

def complete(system_prompt: str, content: Optional[str] = None, max_tokens: int = 1500) -> str:
    provider = (settings.llm_provider or "openai").lower()
    if provider != "openai":
        raise ValueError("Only 'openai' is supported by this scaffold. Set LLM_PROVIDER=openai")

    from openai import OpenAI
    client = OpenAI(api_key=settings.openai_api_key or None)

    messages = [{"role": "system", "content": system_prompt}]
    if content:
        messages.append({"role": "user", "content": content})

    resp = client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
        temperature=0.2,
        max_tokens=max_tokens,
    )
    return (resp.choices[0].message.content or "").strip()
