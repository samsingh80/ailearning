#!/usr/bin/env python3
"""
Advanced ADK Agent Example

This demonstrates a more sophisticated agent that uses custom tools,
configuration files, and advanced ADK features.
"""

import os
import yaml
import asyncio
import logging
from typing import Dict, Any, List
from pathlib import Path
from dotenv import load_dotenv

from tools.web_search import WebSearchTool
from tools.file_operations import FileOperationsTool
from sap_ai_core_client import SAPAICoreClient, SAPAICoreModel

# Load environment variables
load_dotenv()

class AdvancedAgent:
    def __init__(self, config_path: str = "config/agent_config.yaml"):
        """Initialize the advanced agent with configuration and tools."""
        self.config = self._load_config(config_path)
        self._setup_logging()
        self.tools = self._initialize_tools()
        self.model = self._initialize_model()
        self.logger = logging.getLogger(__name__)

        self.logger.info("AdvancedAgent initialized")

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        config_file = Path(config_path)
        if config_file.exists():
            with open(config_file, 'r') as f:
                return yaml.safe_load(f)
        else:
            # Return default configuration
            return {
                "model": {
                    "provider": "google",
                    "model_name": "gemini-1.5-flash",
                    "temperature": 0.7
                },
                "agent": {
                    "name": "Advanced Agent",
                    "description": "An advanced ADK agent"
                },
                "tools": {
                    "web_search": {"enabled": True},
                    "file_operations": {"enabled": True}
                },
                "logging": {
                    "level": "INFO"
                }
            }

    def _setup_logging(self):
        """Setup logging configuration."""
        log_level = getattr(logging, self.config.get("logging", {}).get("level", "INFO"))
        logging.basicConfig(
            level=log_level,
            format=self.config.get("logging", {}).get("format", "%(asctime)s - %(levelname)s - %(message)s")
        )

    def _initialize_tools(self) -> Dict[str, Any]:
        """Initialize available tools based on configuration."""
        tools = {}

        if self.config.get("tools", {}).get("web_search", {}).get("enabled", True):
            tools["web_search"] = WebSearchTool()

        if self.config.get("tools", {}).get("file_operations", {}).get("enabled", True):
            base_path = self.config.get("tools", {}).get("file_operations", {}).get("base_path", ".")
            tools["file_operations"] = FileOperationsTool(base_path)

        return tools

    def _initialize_model(self):
        """Initialize the model based on configuration."""
        model_config = self.config.get("model", {})
        provider = model_config.get("provider", "sap_ai_core")

        if provider == "sap_ai_core":
            try:
                # Initialize SAP AI Core model
                deployment_id = model_config.get("deployment_id", "").replace("${SAP_AI_CORE_DEPLOYMENT_ID}", os.getenv("SAP_AI_CORE_DEPLOYMENT_ID", ""))
                return SAPAICoreModel(
                    deployment_id=deployment_id,
                    model_name=model_config.get("model_name", "gpt-35-turbo"),
                    temperature=model_config.get("temperature", 0.7),
                    max_tokens=model_config.get("max_tokens", 1000)
                )
            except Exception as e:
                self.logger.warning(f"Failed to initialize SAP AI Core model: {str(e)}")
                return None
        else:
            self.logger.warning(f"Unsupported model provider: {provider}")
            return None

    async def process_command(self, command: str) -> str:
        """Process a user command and return the response."""
        command = command.strip().lower()

        if command.startswith("search "):
            query = command[7:]  # Remove "search " prefix
            return await self._handle_search(query)

        elif command.startswith("file "):
            file_command = command[5:]  # Remove "file " prefix
            return await self._handle_file_operation(file_command)

        elif command == "help":
            return self._get_help_message()

        elif command == "config":
            return self._get_config_info()

        elif command == "tools":
            return self._get_tools_info()

        else:
            return await self._handle_general_query(command)

    async def _handle_search(self, query: str) -> str:
        """Handle web search requests."""
        if "web_search" not in self.tools:
            return "❌ Web search tool is not available."

        try:
            search_tool = self.tools["web_search"]
            results = await search_tool.execute(query)

            if results["status"] == "success":
                response = f"🔍 Search results for '{query}':\n\n"
                for i, result in enumerate(results["results"], 1):
                    response += f"{i}. **{result['title']}**\n"
                    response += f"   {result['snippet']}\n"
                    response += f"   🔗 {result['url']}\n\n"
                return response
            else:
                return f"❌ Search failed: {results.get('message', 'Unknown error')}"

        except Exception as e:
            self.logger.error(f"Search error: {str(e)}")
            return f"❌ Search error: {str(e)}"

    async def _handle_file_operation(self, file_command: str) -> str:
        """Handle file operation requests."""
        if "file_operations" not in self.tools:
            return "❌ File operations tool is not available."

        try:
            parts = file_command.split(" ", 2)
            if len(parts) < 2:
                return "❌ Invalid file command. Usage: file <operation> <path> [content]"

            operation = parts[0]
            path = parts[1]
            content = parts[2] if len(parts) > 2 else None

            file_tool = self.tools["file_operations"]
            result = await file_tool.execute(operation, path, content)

            if result["status"] == "success":
                if operation == "read":
                    return f"📄 **File Content ({path}):**\n\n```\n{result['content']}\n```"
                elif operation == "write":
                    return f"✅ File written successfully: {path} ({result['bytes_written']} bytes)"
                elif operation == "list":
                    response = f"📁 **Directory Contents ({path}):**\n\n"
                    for item in result["items"]:
                        icon = "📁" if item["type"] == "directory" else "📄"
                        size = f" ({item['size']} bytes)" if item["size"] is not None else ""
                        response += f"{icon} {item['name']}{size}\n"
                    return response
                elif operation == "exists":
                    status = "✅ exists" if result["exists"] else "❌ does not exist"
                    return f"📍 {path}: {status}"
                elif operation == "delete":
                    return f"🗑️  Deleted: {path}"
                else:
                    return f"✅ Operation '{operation}' completed successfully"
            else:
                return f"❌ File operation failed: {result.get('message', 'Unknown error')}"

        except Exception as e:
            self.logger.error(f"File operation error: {str(e)}")
            return f"❌ File operation error: {str(e)}"

    async def _handle_general_query(self, query: str) -> str:
        """Handle general queries using the LLM."""
        if self.model is None:
            return "❌ Model not available. Please check your SAP AI Core configuration."

        try:
            # Use SAP AI Core model to process the query
            response = await self.model.generate(query)
            return f"🤖 **Agent Response:**\n\n{response}"
        except Exception as e:
            self.logger.error(f"Model query error: {str(e)}")
            return f"❌ Error processing query: {str(e)}"

    def _get_help_message(self) -> str:
        """Get help message with available commands."""
        return """🤖 **Advanced ADK Agent Help**

Available commands:
- `search <query>` - Search the web for information
- `file read <path>` - Read a file
- `file write <path> <content>` - Write to a file
- `file list <path>` - List directory contents
- `file exists <path>` - Check if file/directory exists
- `file delete <path>` - Delete a file
- `config` - Show current configuration
- `tools` - Show available tools
- `help` - Show this help message
- `quit` - Exit the agent

Examples:
- `search python programming`
- `file read README.md`
- `file write test.txt Hello World`
- `file list .`"""

    def _get_config_info(self) -> str:
        """Get current configuration information."""
        model_info = self.config.get("model", {})
        agent_info = self.config.get("agent", {})

        return f"""⚙️  **Agent Configuration:**

**Model:**
- Provider: {model_info.get('provider', 'unknown')}
- Model: {model_info.get('model_name', 'unknown')}
- Temperature: {model_info.get('temperature', 'default')}

**Agent:**
- Name: {agent_info.get('name', 'Advanced Agent')}
- Description: {agent_info.get('description', 'No description')}

**Tools:** {len(self.tools)} tools available
**Config File:** {'✅ Loaded' if Path('config/agent_config.yaml').exists() else '❌ Using defaults'}"""

    def _get_tools_info(self) -> str:
        """Get information about available tools."""
        if not self.tools:
            return "❌ No tools available."

        response = "🔧 **Available Tools:**\n\n"
        for name, tool in self.tools.items():
            response += f"- **{name}**: {tool.description}\n"

        return response

    async def run_interactive(self):
        """Run the agent in interactive mode."""
        print(f"🤖 {self.config['agent']['name']} is ready!")
        print("Type 'help' for available commands or 'quit' to exit\n")

        while True:
            try:
                user_input = input(f"{self.config['agent']['name']}> ").strip()

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                if not user_input:
                    continue

                response = await self.process_command(user_input)
                print(response)
                print()

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                self.logger.error(f"Interactive mode error: {str(e)}")
                print(f"❌ Error: {str(e)}")

def main():
    """Main function to run the advanced agent."""
    # Check if API key is available
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY not found in environment variables.")
        print("Please set up your .env file with your Google API key.")
        print("For now, running in demo mode...\n")

    try:
        agent = AdvancedAgent()
        asyncio.run(agent.run_interactive())
    except Exception as e:
        print(f"❌ Failed to start agent: {str(e)}")
        return 1

    return 0

if __name__ == "__main__":
    exit(main())