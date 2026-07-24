import os
from typing import Any


def create_chat_client() -> Any:
    provider = os.getenv("MODEL_PROVIDER", "groq").lower()

    if provider == "groq":
        from openai import AsyncOpenAI
        from agent_framework.openai import OpenAIChatCompletionClient

        groq_client = AsyncOpenAI(
            api_key=os.getenv("GROQ_API_KEY") or "missing-groq-api-key",
            base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
        )

        return OpenAIChatCompletionClient(
            model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            async_client=groq_client,
        )

    if provider == "ollama":
        from agent_framework.ollama import OllamaChatClient

        return OllamaChatClient(
            model_id=os.getenv("OLLAMA_MODEL_ID", "qwen3:4b")
        )

    if provider == "foundry":
        from azure.identity import AzureCliCredential
        from agent_framework.foundry import FoundryChatClient

        endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
        model = os.environ["FOUNDRY_MODEL"]

        return FoundryChatClient(
            project_endpoint=endpoint,
            model=model,
            credential=AzureCliCredential(),
        )

    raise ValueError(f"Proveedor no soportado: {provider}")
