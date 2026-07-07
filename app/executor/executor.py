from app.tools.registry import ToolRegistry


class ToolExecutor:

    def __init__(self):
        self.registry = ToolRegistry()

    def execute(self, tool_name: str, **kwargs):
        return self.registry.execute(tool_name, **kwargs)
