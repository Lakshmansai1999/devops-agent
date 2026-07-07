from app.memory.conversation import ConversationMemory
from app.services.llm_service import LLMService
from app.tools.registry import ToolRegistry
from app.tools.router import ToolRouter


class DevOpsAgent:
    def __init__(self):
        # Initialize conversation memory
        self.memory = ConversationMemory()

        # Initialize the LLM service (Gemini)
        self.llm = LLMService()

        # Initialize tool registry
        self.tools = ToolRegistry()

        # Initialize tool router
        self.router = ToolRouter()

    def chat(self, message: str) -> str:
        """
        Main entry point for processing user messages.
        1. Check if a local tool should handle the request.
        2. If yes, execute the tool.
        3. Otherwise, send the conversation to the LLM.
        """

        # Check whether a tool should be used
        tool = self.router.find_tool(message)

        if tool:
            tool_name, command = tool

            try:
                result = self.tools.execute(tool_name, command)

                if result.get("success"):
                    return result["output"]

                return result.get("error", "Tool execution failed.")

            except Exception as e:
                return f"Tool Error: {str(e)}"

        # Store user message
        self.memory.add_user_message(message)

        # Ask the LLM
        response = self.llm.chat(
            self.memory.get_messages()
        )

        # Store assistant response
        self.memory.add_assistant_message(response)

        return response

    def reset(self):
        """Clear the conversation history."""
        self.memory.clear()
