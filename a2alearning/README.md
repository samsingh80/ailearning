# A2A Learning - Google ADK with SAP AI Core

This project demonstrates how to integrate Google Agent Development Kit (ADK) with SAP AI Core for enterprise AI deployments.

## What is this project?

This sample shows how to:
- Use Google ADK framework with SAP AI Core instead of direct API keys
- Connect to models deployed in SAP AI Core
- Build enterprise-ready AI agents with proper authentication
- Leverage SAP's enterprise security and governance

## Architecture

```
ADK Agent → SAP AI Core Client → OAuth 2.0 → SAP AI Core → Deployed Models
```

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. SAP AI Core Configuration
```bash
cp .env.example .env
```

Edit `.env` with your SAP AI Core details:
```bash
# SAP AI Core Configuration
SAP_AI_CORE_BASE_URL=https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com
SAP_AI_CORE_CLIENT_ID=your_client_id_here
SAP_AI_CORE_CLIENT_SECRET=your_client_secret_here
SAP_AI_CORE_AUTH_URL=https://your-tenant.authentication.eu-central-1.hana.ondemand.com/oauth/token
SAP_AI_CORE_RESOURCE_GROUP=default
SAP_AI_CORE_DEPLOYMENT_ID=your_deployment_id_here
SAP_AI_CORE_MODEL_NAME=gpt-35-turbo
```

### 3. Run the Agents

**SAP AI Core Agent (Recommended):**
```bash
python sap_ai_core_agent.py
```

**Advanced Agent with SAP AI Core:**
```bash
python advanced_agent.py
```

**Simple Demo Agents:**
```bash
python simple_agent.py          # Basic demo
python workflow_agent.py        # Workflow demo
```

## Project Structure

```
a2alearning/
├── sap_ai_core_client.py     # SAP AI Core integration client
├── sap_ai_core_agent.py      # Main SAP AI Core agent
├── advanced_agent.py         # Advanced agent with tools
├── simple_agent.py           # Basic demo agent
├── workflow_agent.py         # Workflow demo agent
├── config/
│   └── agent_config.yaml     # Configuration settings
└── tools/
    ├── web_search.py          # Web search tool
    └── file_operations.py     # File operations tool
```

## SAP AI Core Setup

1. **Deploy a Model in SAP AI Core**
   - Use SAP AI Launchpad or APIs to deploy your preferred model
   - Note the deployment ID for configuration

2. **Create Service Credentials**
   - Create an OAuth client in SAP BTP Cockpit
   - Get client ID, secret, and auth URL

3. **Configure Resource Group**
   - Ensure your deployment is in the correct resource group
   - Update the resource group in your `.env` file

## Features

- **Enterprise Authentication**: OAuth 2.0 with SAP AI Core
- **Model Flexibility**: Support for various models deployed in SAP AI Core
- **Tool Integration**: Custom tools for web search and file operations
- **Configuration Management**: YAML-based configuration
- **Health Monitoring**: Built-in health checks and deployment status

## Commands

When running the SAP AI Core agent, you can use:
- `deployments` - List available deployments
- `status` - Check deployment status
- `health` - Check SAP AI Core connectivity
- Regular chat messages for AI interaction

## Learn More

- [SAP AI Core Documentation](https://help.sap.com/docs/AI_CORE)
- [ADK Documentation](https://google.github.io/adk-docs/)
- [SAP AI Launchpad](https://help.sap.com/docs/AI_LAUNCHPAD)