import httpx
import os
import json

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

async def stream_openrouter(model_name: str, prompt: str):

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",   # Required by OpenRouter
        "X-Title": "OpenAgentHub"             # Required by OpenRouter
    }

    payload = {
        "model": model_name,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": True
    }

    async with httpx.AsyncClient(timeout=None) as client:
        async with client.stream("POST", url, headers=headers, json=payload) as response:

            # 🔥 Important — Check if request failed
            if response.status_code != 200:
                error_text = await response.aread()
                yield f"\n[OpenRouter Error: {error_text.decode()}]"
                return

            async for line in response.aiter_lines():

                if not line:
                    continue

                if line.startswith("data: "):

                    data = line.replace("data: ", "").strip()

                    if data == "[DONE]":
                        break

                    try:
                        parsed = json.loads(data)
                        delta = parsed["choices"][0]["delta"]

                        if "content" in delta:
                            yield delta["content"]

                    except Exception:
                        continue