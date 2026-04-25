from core.logger import logger
from core.exceptions import ToolError

class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name, func):
        logger.info(f"Registering tool: {name}")
        self.tools[name] = func

    def execute(self, name, args):
        try:
            if name not in self.tools:
                raise ToolError(f"Tool '{name}' not found")

            logger.info(f"Executing tool: {name}")
            return self.tools[name](**(args or {}))

        except Exception as e:
            logger.error(f"Tool execution failed: {str(e)}")
            raise ToolError(str(e))
