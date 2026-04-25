import subprocess
from core.logger import logger
from core.exceptions import LLMError
from core.config import config

class LLMEngine:
    def __init__(self):
        self.model = config.MODEL_NAME

    def generate(self, prompt: str) -> str:
        try:
            logger.info(f"Calling LLM: {self.model}")

            result = subprocess.run(
                [config.OLLAMA_BIN, "run", self.model],
                capture_output=True,
                text=True
                ,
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
