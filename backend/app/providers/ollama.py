import httpx

from app.providers.errors import ProviderError, ProviderTimeoutError


class OllamaProvider:
    name = "ollama"

    def summarize(self, text: str, instruction: str) -> str:
        try:
            response = httpx.post(
                "http://127.0.0.1:11434/api/chat",
                json={
                    "model": "qwen2.5:1.5b",
                    "stream": False,
                    "messages": [
                        {"role": "system", "content": instruction},
                        {"role": "user", "content": text},
                    ],
                },
                timeout=60.0,
            )
            response.raise_for_status()
        except httpx.TimeoutException as error:
            raise ProviderTimeoutError(
                "Ollamaの応答がタイムアウトしました。"
            ) from error
        except httpx.HTTPError as error:
            raise ProviderError("Ollamaとの通信に失敗しました。") from error

        try:
            summary = response.json()["message"]["content"]
        except (ValueError, KeyError, TypeError) as error:
            raise ProviderError("Ollamaの応答形式が不正です") from error

        if not isinstance(summary, str) or not summary.strip():
            raise ProviderError("Ollamaの要約が空化、文字列ではありません。")

        return summary.strip()
