LINUX_TOOL_SCHEMA = {
    "name": "linux_system",
    "description": "Execute safe Linux system commands.",
    "parameters": {
        "type": "object",
        "properties": {
            "command": {
                "type": "string",
                "enum": [
                    "pwd",
                    "hostname",
                    "whoami",
                    "disk",
                    "memory",
                    "uptime",
                    "processes"
                ]
            }
        },
        "required": ["command"]
    }
}
