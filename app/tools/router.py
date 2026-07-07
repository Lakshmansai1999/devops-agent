class ToolRouter:

    TOOL_MAP = {
        # Linux
    	"pwd": ("linux", "pwd"),
    	"directory": ("linux", "pwd"),
    	"current directory": ("linux", "pwd"),

    	"disk": ("linux", "disk"),
    	"disk usage": ("linux", "disk"),

    	"memory": ("linux", "memory"),
    	"ram": ("linux", "memory"),

    	"hostname": ("linux", "hostname"),
    	"whoami": ("linux", "whoami"),

    	"process": ("linux", "processes"),

    	# Git
    	"git status": ("git", "status"),
    	"status": ("git", "status"),

    	"branch": ("git", "branch"),
    	"current branch": ("git", "branch"),

    	"last commit": ("git", "log"),
    	"git log": ("git", "log"),
    	"commits": ("git", "log"),

    	"remote": ("git", "remote"),

    	"diff": ("git", "diff"),
    }

    def find_tool(self, message: str):

        message = message.lower()

        for keyword, tool in self.TOOL_MAP.items():
            if keyword in message:
                return tool

        return None
