"""Communication avec Ollama via l'API HTTP."""

import json

import requests

from config import OLLAMA_URL, TIMEOUT


class OllamaError(Exception):
    """Erreur de communication avec Ollama."""


def list_models():
    """Retourne la liste des modèles installés dans Ollama."""
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=10)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except requests.exceptions.ConnectionError:
        raise OllamaError("Ollama n'est pas lancé. Démarre l'application Ollama.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Impossible de récupérer les modèles : {e}")


def _payload(model, messages, temperature, stream):
    return {
        "model": model,
        "messages": messages,
        "stream": stream,
        "options": {"temperature": temperature},
    }


def chat(model, messages, temperature=0.7):
    """Envoie la conversation au modèle et retourne la réponse complète."""
    try:
        r = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json=_payload(model, messages, temperature, False),
            timeout=TIMEOUT,
        )
        r.raise_for_status()
        return r.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        raise OllamaError("Ollama n'est pas lancé. Démarre l'application Ollama.")
    except requests.exceptions.Timeout:
        raise OllamaError("Le modèle met trop de temps à répondre.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication avec Ollama : {e}")


def chat_stream(model, messages, temperature=0.7):
    """Envoie la conversation et retourne la réponse morceau par morceau (streaming)."""
    try:
        with requests.post(
            f"{OLLAMA_URL}/api/chat",
            json=_payload(model, messages, temperature, True),
            stream=True,
            timeout=TIMEOUT,
        ) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if not line:
                    continue
                data = json.loads(line)
                if "error" in data:
                    raise OllamaError(data["error"])
                yield data.get("message", {}).get("content", "")
                if data.get("done"):
                    break
    except requests.exceptions.ConnectionError:
        raise OllamaError("Ollama n'est pas lancé. Démarre l'application Ollama.")
    except requests.exceptions.Timeout:
        raise OllamaError("Le modèle met trop de temps à répondre.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication avec Ollama : {e}")
