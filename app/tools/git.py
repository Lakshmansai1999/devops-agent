import subprocess

from app.tools.base import BaseTool


class GitTool(BaseTool):

    SAFE_COMMANDS = {
        "status": ["git", "status"],
        "branch": ["git", "branch", "--show-current"],
        "log": ["git", "log", "--oneline", "-5"],
        "remote": ["git", "remote", "-v"],
        "diff": ["git", "diff"],
    }

    @property
    def name(self):
        return "git"

    @property
    def description(self):
        return "Execute safe Git commands."

    def execute(self, command):

        if command not in self.SAFE_COMMANDS:
            return {
                "success": False,
                "error": "Unsupported Git command"
            }

        try:
            result = subprocess.run(
                self.SAFE_COMMANDS[command],
                capture_output=True,
                text=True
            )

            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "error": result.stderr
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
