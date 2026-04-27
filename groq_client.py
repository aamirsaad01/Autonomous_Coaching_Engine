"""Groq client helpers for async and sync inference calls."""

import asyncio
import json
import os

from dotenv import load_dotenv

load_dotenv()


async def call_groq_with_tools(
    prompt: str,
    system_prompt: str = None,
    model: str = "llama-3.3-70b-versatile",
    max_tokens: int = 1024,
) -> str:
    """Call Groq chat completion API and return text content."""
    from groq import AsyncGroq

    client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    # Keep a JSON-serializable payload preview handy for debugging/logging.
    _payload_preview = json.dumps(messages)

    response = await client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.7,
    )
    return response.choices[0].message.content


def call_groq_sync(
    prompt: str,
    system_prompt: str = None,
    model: str = "llama-3.3-70b-versatile",
    max_tokens: int = 1024,
) -> str:
    """Synchronous wrapper around the async Groq call."""
    return asyncio.run(
        call_groq_with_tools(
            prompt=prompt,
            system_prompt=system_prompt,
            model=model,
            max_tokens=max_tokens,
        )
    )


async def test_function() -> None:
    """Simple smoke test for Groq client connectivity."""
    response = await call_groq_with_tools("What is 2+2?")
    print(f"Groq response: {response}")


if __name__ == "__main__":
    asyncio.run(test_function())
