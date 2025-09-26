#!/usr/bin/env python3
"""
Workflow Agent Example

This demonstrates a more complex agent that can execute multi-step workflows
using the Google Agent Development Kit.
"""

import os
from typing import List, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class WorkflowAgent:
    def __init__(self):
        """Initialize the workflow agent with ADK components."""
        self.name = "WorkflowAgent"
        self.description = "An agent that can execute multi-step workflows"

    def create_research_workflow(self) -> Dict[str, Any]:
        """Create a sample research workflow."""
        return {
            "name": "research_workflow",
            "description": "A workflow for researching a topic",
            "steps": [
                {
                    "name": "gather_information",
                    "type": "llm_task",
                    "description": "Gather initial information about the topic",
                    "prompt": "Research the following topic and provide key information: {topic}"
                },
                {
                    "name": "analyze_sources",
                    "type": "llm_task",
                    "description": "Analyze the gathered information",
                    "prompt": "Analyze the following information and identify key themes: {information}"
                },
                {
                    "name": "create_summary",
                    "type": "llm_task",
                    "description": "Create a comprehensive summary",
                    "prompt": "Create a summary report based on the analysis: {analysis}"
                }
            ]
        }

    def create_data_analysis_workflow(self) -> Dict[str, Any]:
        """Create a sample data analysis workflow."""
        return {
            "name": "data_analysis_workflow",
            "description": "A workflow for analyzing data",
            "steps": [
                {
                    "name": "load_data",
                    "type": "tool_task",
                    "description": "Load data from source",
                    "tool": "data_loader"
                },
                {
                    "name": "clean_data",
                    "type": "tool_task",
                    "description": "Clean and preprocess the data",
                    "tool": "data_cleaner"
                },
                {
                    "name": "analyze_data",
                    "type": "llm_task",
                    "description": "Perform statistical analysis",
                    "prompt": "Analyze the following cleaned data and provide insights: {data}"
                },
                {
                    "name": "generate_report",
                    "type": "llm_task",
                    "description": "Generate analysis report",
                    "prompt": "Create a data analysis report with visualizations: {analysis}"
                }
            ]
        }

    async def execute_workflow(self, workflow: Dict[str, Any], inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a workflow with given inputs."""
        results = {}
        current_context = inputs.copy()

        print(f"🔄 Executing workflow: {workflow['name']}")

        for i, step in enumerate(workflow['steps'], 1):
            print(f"📋 Step {i}/{len(workflow['steps'])}: {step['description']}")

            try:
                if step['type'] == 'llm_task':
                    # Simulate LLM task execution
                    result = f"[Simulated result for {step['name']} with context: {current_context}]"
                elif step['type'] == 'tool_task':
                    # Simulate tool execution
                    result = f"[Simulated {step['tool']} execution result]"
                else:
                    result = f"[Unknown task type: {step['type']}]"

                results[step['name']] = result
                current_context[step['name']] = result
                print(f"✅ Completed: {step['name']}")

            except Exception as e:
                print(f"❌ Error in step {step['name']}: {str(e)}")
                results[step['name']] = f"Error: {str(e)}"

        print(f"🎉 Workflow '{workflow['name']}' completed!")
        return results

    def list_available_workflows(self) -> List[str]:
        """List all available workflows."""
        return ["research_workflow", "data_analysis_workflow"]

    async def run_interactive(self):
        """Run the workflow agent in interactive mode."""
        print("🤖 Workflow ADK Agent is ready!")
        print("Available workflows:")
        for workflow in self.list_available_workflows():
            print(f"  - {workflow}")
        print("\nCommands:")
        print("  - 'run <workflow_name>' to execute a workflow")
        print("  - 'list' to show available workflows")
        print("  - 'quit' to exit\n")

        while True:
            try:
                user_input = input("WorkflowAgent> ").strip()

                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break

                if user_input.lower() == 'list':
                    print("Available workflows:")
                    for workflow in self.list_available_workflows():
                        print(f"  - {workflow}")
                    continue

                if user_input.lower().startswith('run '):
                    workflow_name = user_input[4:].strip()

                    if workflow_name == 'research_workflow':
                        topic = input("Enter research topic: ").strip()
                        workflow = self.create_research_workflow()
                        inputs = {"topic": topic}
                        await self.execute_workflow(workflow, inputs)

                    elif workflow_name == 'data_analysis_workflow':
                        data_source = input("Enter data source: ").strip()
                        workflow = self.create_data_analysis_workflow()
                        inputs = {"data_source": data_source}
                        await self.execute_workflow(workflow, inputs)

                    else:
                        print(f"❌ Unknown workflow: {workflow_name}")
                        print("Use 'list' to see available workflows")

                    continue

                if not user_input:
                    continue

                print("❓ Unknown command. Try 'list', 'run <workflow>', or 'quit'")

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")

def main():
    """Main function to run the workflow agent."""
    import asyncio

    # Check if API key is available
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY not found in environment variables.")
        print("Please set up your .env file with your Google API key.")
        print("For now, running in demo mode...\n")

    agent = WorkflowAgent()
    asyncio.run(agent.run_interactive())

if __name__ == "__main__":
    main()