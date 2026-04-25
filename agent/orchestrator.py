from core.logger import logger
from core.exceptions import AIFrameworkError
from core.config import config

class Orchestrator:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.history = []

    def run(self, user_input):
        try:
            logger.info(f"User input: {user_input}")

            self.history.append(user_input)
            self.history = self.history[-config.MAX_HISTORY:]

            prompt = "\n".join(f"User: {msg}" for msg in self.history)
            response = self.llm.generate(prompt)

            # (Simple version: no tool parsing yet)
            return response

        except AIFrameworkError as e:
            return f"Handled Error: {str(e)}"

        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return "Something went wrong."
