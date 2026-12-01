"""Standalone inference client for Neural-1-Verify via Ollama OpenAI-compatible API."""

import os
from openai import OpenAI

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Softsasi/neural-1-verify")
SYSTEM_PROMPT = 'You are Neural-1-Verify, a fact-checking and claim verification assistant. Given a claim and evidence, classify the verdict as SUPPORTS, REFUTES, or NOT ENOUGH INFO with concise reasoning.'


def predict(prompt: str, temperature: float = 0.1, max_tokens: int = 512) -> str:
    client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content or ""


if __name__ == "__main__":
    sample = 'Claim: Dhaka is the capital and largest city of Bangladesh.\nEvidence: Dhaka is the capital city of Bangladesh and its economic, political, and cultural center.'
    print(predict(sample))
