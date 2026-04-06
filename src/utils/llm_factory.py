"""
LLM Provider Factory
Ollama (local) as primary, Gemini as fallback.
Manager agent always uses Gemini for reliable hierarchical delegation.
"""
import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()


def get_llm(provider: str = None, temperature: float = 0.1):
    """Return a CrewAI-compatible LLM instance."""
    provider = provider or os.getenv("LLM_PROVIDER", "gemini")

    if provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        print(f"[LLM Factory] Using Ollama: {model}")
        return LLM(
            model=model,
            provider="ollama",
            base_url=base_url,
            temperature=temperature,
        )

    elif provider == "gemini":
        model = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview")
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not set. Add it to your .env file.")
        print(f"[LLM Factory] Using Gemini: {model}")
        return LLM(
            model=model,
            provider="gemini",
            api_key=api_key,
            temperature=temperature,
        )

    else:
        raise ValueError(f"Unknown LLM provider: '{provider}'. Use 'ollama' or 'gemini'.")


def get_manager_llm():
    """
    Manager LLM for hierarchical process delegation.
    Always Gemini — smaller Ollama models struggle with CrewAI's
    JSON-based task delegation schema.
    """
    provider = os.getenv("MANAGER_LLM_PROVIDER", "gemini")
    print(f"[LLM Factory] Manager LLM: {provider}")
    return get_llm(provider=provider, temperature=0.0)
