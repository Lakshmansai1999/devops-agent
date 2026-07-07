import subprocess

from app.tools.base import BaseTool


class LinuxTool(BaseTool):

    SAFE_COMMANDS = {
        "pwd": ["pwd"],
        "hostname": ["hostname"],
        "whoami": ["whoami"],
        "disk": ["df", "-h"],
        "memory": ["free", "-h"],
        "uptime": ["uptime"],
        "processes": ["ps", "-ef"],
    }

    @property
    def name(self):
        return "linux_system"

    @property
    def description(self):
        return "Execute safe Linux commands."

    def execute(self, command):

        if command not in self.SAFE_COMMANDS:
            return {
                "success": False,
                "output": "Unsupported command."
            }

        result = subprocess.run(
            self.SAFE_COMMANDS[command],
            capture_output=True,
            text=True
        )

        return {
            "success": result.returncode == 0,
            "output": result.stdout if result.stdout else result.stderr
        }
