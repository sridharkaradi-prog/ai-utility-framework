from core.logger import logger
from core.exceptions import AIFrameworkError

class Orchestrator:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools

    def run(self, user_input):
        try:
            logger.info(f"User input: {user_input}")

            response = self.llm.generate(user_input)

            # (Simple version: no tool parsing yet)
            return response

        except AIFrameworkError as e:
            return f"Handled Error: {str(e)}"

        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return "Something went wrong."
