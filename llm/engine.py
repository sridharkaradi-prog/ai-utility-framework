import subprocess
from core.logger import logger
from core.exceptions import LLMError
from core.config import config

class LLMEngine:
    def __init__(self):
        self.model = config.MODEL_NAME
        self._ensure_model_available()

    def _ensure_model_available(self) -> None:
        try:
            result = subprocess.run(
                [config.OLLAMA_BIN, "list"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
            )
        except FileNotFoundError as e:
            raise LLMError(f"Ollama binary not found: {config.OLLAMA_BIN}") from e
        except Exception:
            # If `ollama list` fails for any other reason, let `generate()` surface it.
            return

        if result.returncode != 0:
            return

        names = []
        for line in (result.stdout or "").splitlines():
            line = line.strip()
            if not line or line.startswith("NAME"):
                continue
            names.append(line.split()[0])

        model_lower = (self.model or "").lower()
        if model_lower and not any(n.lower() == model_lower or n.lower().startswith(model_lower + ":") for n in names):
            raise LLMError(f"Model '{self.model}' not found in Ollama. Run: ollama pull {self.model}")

    def generate(self, prompt: str) -> str:
        try:
            logger.info(f"Calling LLM: {self.model}")

            result = subprocess.run(
                [config.OLLAMA_BIN, "run", self.model],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                input=prompt,
                timeout=config.OLLAMA_TIMEOUT_SEC
            )

            if result.returncode != 0:
                raise LLMError(result.stderr)

            logger.info("LLM response received")
            return result.stdout.strip()

        except FileNotFoundError as e:
            logger.error(f"Ollama binary not found: {config.OLLAMA_BIN}")
            raise LLMError(f"Ollama binary not found: {config.OLLAMA_BIN}") from e

        except subprocess.TimeoutExpired as e:
            logger.error("LLM call timed out")
            raise LLMError("LLM call timed out") from e

        except Exception as e:
            logger.error(f"LLM failed: {str(e)}")
            raise LLMError(str(e)) from e
