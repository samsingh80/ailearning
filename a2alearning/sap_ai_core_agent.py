#!/usr/bin/env python3
"""
SAP AI Core Agent Example

This demonstrates how to create an ADK agent that connects to SAP AI Core
instead of using direct API keys for OpenAI or Google.
"""

import os
import asyncio
import logging
from typing import Dict, Any, List
from dotenv import load_dotenv

from sap_ai_core_client import SAPAICoreClient, SAPAICoreModel

# Load environment variables
load_dotenv()

class SAPAICoreAgent:
    """An ADK agent that uses SAP AI Core for model inference."""

    def __init__(self):
        """Initialize the SAP AI Core agent."""
        self.name = "SAP AI Core Agent"
        self.description = "An agent powered by models deployed in SAP AI Core"

        # Initialize SAP AI Core client and model
        try:
            self.client = SAPAICoreClient()
            self.model = SAPAICoreModel(client=self.client)
            self.logger = logging.getLogger(__name__)
            self.logger.info("SAP AI Core Agent initialized successfully")
        except Exception as e:
            self.logger = logging.getLogger(__name__)
            self.logger.error(f"Failed to initialize SAP AI Core client: {str(e)}")
            raise

    async def health_check(self) -> bool:
        """Check if SAP AI Core is accessible."""
        try:
            return await self.client.health_check()
        except Exception as e:
            self.logger.error(f"Health check failed: {str(e)}")
            return False

    async def list_deployments(self) -> List[Dict[str, Any]]:
        """List available deployments in SAP AI Core."""
        try:
            deployments = await self.client.list_deployments()
            return deployments
        except Exception as e:
            self.logger.error(f"Failed to list deployments: {str(e)}")
            return []

    async def get_deployment_status(self, deployment_id: str = None) -> Dict[str, Any]:
        """Get status of a specific deployment."""
        deployment_id = deployment_id or self.model.deployment_id
        try:
            return await self.client.get_deployment_info(deployment_id)
        except Exception as e:
            self.logger.error(f"Failed to get deployment status: {str(e)}")
            return {"error": str(e)}

    async def chat(self, message: str, conversation_history: List[Dict[str, str]] = None) -> str:
        """Send a chat message to the SAP AI Core model."""
        try:
            # Build conversation messages
            messages = conversation_history or []
            messages.append({"role": "user", "content": message})

            # Get response from SAP AI Core
            response = await self.model.chat(messages)
            return response

        except Exception as e:
            error_msg = f"Error in chat: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    async def generate_text(self, prompt: str, **kwargs) -> str:
        """Generate text using the SAP AI Core model."""
        try:
            response = await self.model.generate(prompt, **kwargs)
            return response
        except Exception as e:
            error_msg = f"Error generating text: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    async def run_interactive(self):
        """Run the agent in interactive mode."""
        print(f"🤖 {self.name} is starting...")

        # Perform health check
        print("🔍 Checking SAP AI Core connectivity...")
        is_healthy = await self.health_check()
        if not is_healthy:
            print("❌ Failed to connect to SAP AI Core. Please check your configuration.")
            return

        print("✅ Connected to SAP AI Core successfully!")

        # Show deployment info
        try:
            deployment_info = await self.get_deployment_status()
            if "error" not in deployment_info:
                print(f"📊 Using deployment: {deployment_info.get('id', 'unknown')}")
                print(f"🎯 Model: {self.model.model_name}")
                print(f"🔧 Status: {deployment_info.get('status', 'unknown')}")
            else:
                print(f"⚠️  Deployment status check failed: {deployment_info['error']}")
        except Exception as e:
            print(f"⚠️  Could not retrieve deployment info: {str(e)}")

        print("\n🎉 Agent is ready! Type your messages or commands:")
        print("Commands:")
        print("  - 'deployments' - List available deployments")
        print("  - 'status' - Check deployment status")
        print("  - 'health' - Check SAP AI Core health")
        print("  - 'quit' - Exit the agent")
        print()

        conversation_history = []

        while True:
            try:
                user_input = input("You: ").strip()

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                if not user_input:
                    continue

                # Handle special commands
                if user_input.lower() == 'deployments':
                    print("📋 Listing deployments...")
                    deployments = await self.list_deployments()
                    if deployments:
                        for deployment in deployments[:5]:  # Show first 5
                            print(f"  🚀 {deployment.get('id', 'unknown')} - {deployment.get('status', 'unknown')}")
                    else:
                        print("  No deployments found or error occurred")
                    continue

                elif user_input.lower() == 'status':
                    print("📊 Checking deployment status...")
                    status = await self.get_deployment_status()
                    if "error" not in status:
                        print(f"  Status: {status.get('status', 'unknown')}")
                        print(f"  Target: {status.get('targetStatus', 'unknown')}")
                        print(f"  Created: {status.get('createdAt', 'unknown')}")
                    else:
                        print(f"  Error: {status['error']}")
                    continue

                elif user_input.lower() == 'health':
                    print("🔍 Checking SAP AI Core health...")
                    is_healthy = await self.health_check()
                    print(f"  Health: {'✅ OK' if is_healthy else '❌ Failed'}")
                    continue

                # Regular chat
                print("🤖 Agent: ", end="", flush=True)
                response = await self.chat(user_input, conversation_history.copy())
                print(response)

                # Update conversation history
                conversation_history.append({"role": "user", "content": user_input})
                conversation_history.append({"role": "assistant", "content": response})

                # Keep conversation history manageable (last 10 exchanges)
                if len(conversation_history) > 20:
                    conversation_history = conversation_history[-20:]

                print()

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")
                self.logger.error(f"Interactive mode error: {str(e)}")

def main():
    """Main function to run the SAP AI Core agent."""
    # Setup logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    # Check configuration
    required_env_vars = [
        "SAP_AI_CORE_BASE_URL",
        "SAP_AI_CORE_CLIENT_ID",
        "SAP_AI_CORE_CLIENT_SECRET",
        "SAP_AI_CORE_AUTH_URL",
        "SAP_AI_CORE_DEPLOYMENT_ID"
    ]

    missing_vars = [var for var in required_env_vars if not os.getenv(var)]
    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set up your .env file with SAP AI Core configuration.")
        return 1

    try:
        agent = SAPAICoreAgent()
        asyncio.run(agent.run_interactive())
    except Exception as e:
        print(f"❌ Failed to start agent: {str(e)}")
        return 1

    return 0

if __name__ == "__main__":
    exit(main())