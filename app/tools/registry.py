from app.tools.linux import LinuxTool
from app.tools.git import GitTool


class ToolRegistry:

    def __init__(self):
        self.tools = {
            "linux": LinuxTool(),
            "git": GitTool()
        }

    def get_tool(self, tool_name):
        return self.tools.get(tool_name)

    def execute(self, tool_name, command):
        tool = self.get_tool(tool_name)

        if tool is None:
            return {
                "success": False,
                "error": f"Tool '{tool_name}' not found"
            }

        return tool.execute(command=command)
