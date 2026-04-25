class AIFrameworkError(Exception):
    pass

class LLMError(AIFrameworkError):
    pass

class ToolError(AIFrameworkError):
    pass

class ConfigError(AIFrameworkError):
    pass