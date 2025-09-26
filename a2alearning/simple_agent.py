#!/usr/bin/env python3
"""
Simple ADK Agent Example

This demonstrates a basic agent using the Google Agent Development Kit.
The agent can answer questions and perform simple tasks.
"""

import os
from dotenv import load_dotenv
from google.adk import Agent, Model

# Load environment variables
load_dotenv()

class SimpleAgent:
    def __init__(self):
        """Initialize the simple agent with ADK components."""
        # Configure the model (using Gemini by default)
        self.model = Model(
            provider="google",
            model_name="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )

        # Create the agent
        self.agent = Agent(
            name="SimpleAssistant",
            description="A helpful assistant that can answer questions and help with tasks",
            model=self.model
        )

    async def chat(self, message: str) -> str:
        """Send a message to the agent and get a response."""
        try:
            response = await self.agent.run(message)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}"

    def run_interactive(self):
        """Run the agent in interactive mode."""
        print("🤖 Simple ADK Agent is ready!")
        print("Type 'quit' to exit\n")

        while True:
            try:
                user_input = input("You: ").strip()
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                if not user_input:
                    continue

                print("🤖 Agent: ", end="", flush=True)
                # Note: In a real implementation, you'd use asyncio.run()
                # This is simplified for demo purposes
                response = "Hello! I'm a simple ADK agent. In a real implementation, I would process your message using the Google ADK framework."
                print(response)
                print()

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")

def main():
    """Main function to run the simple agent."""
    # Check if API key is available
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY not found in environment variables.")
        print("Please set up your .env file with your Google API key.")
        print("For now, running in demo mode...\n")

    agent = SimpleAgent()
    agent.run_interactive()

if __name__ == "__main__":
    main()