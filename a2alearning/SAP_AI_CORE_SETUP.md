# SAP AI Core Setup Guide

This guide walks you through setting up SAP AI Core to work with the ADK agents in this project.

## Prerequisites

1. **SAP BTP Account** with AI Core service enabled
2. **SAP AI Launchpad** subscription (optional, for UI management)
3. **Admin/Developer access** to create service keys and deployments

## Step 1: Enable SAP AI Core Service

1. Go to SAP BTP Cockpit
2. Navigate to your subaccount
3. Go to **Services > Service Marketplace**
4. Find and subscribe to **SAP AI Core**
5. Create a service instance

## Step 2: Create Service Credentials

1. In BTP Cockpit, go to **Services > Instances and Subscriptions**
2. Find your SAP AI Core instance
3. Click **Create** next to Service Keys
4. Name your key (e.g., "adk-integration")
5. Copy the generated credentials:
   ```json
   {
     "clientid": "your-client-id",
     "clientsecret": "your-client-secret",
     "url": "https://api.ai.prod.region.aws.ml.hana.ondemand.com",
     "identityzone": "your-tenant",
     "identityzoneid": "zone-id"
   }
   ```

## Step 3: Deploy a Model

### Option A: Using SAP AI Launchpad (Recommended)

1. Access SAP AI Launchpad from BTP Cockpit
2. Go to **ML Operations > Deployments**
3. Click **Create**
4. Select your desired model (e.g., GPT-3.5, GPT-4, etc.)
5. Configure deployment settings:
   - **Resource Group**: `default` or your preferred group
   - **Instance Type**: Based on your needs
6. Deploy and note the **Deployment ID**

### Option B: Using REST API

```bash
# Get access token
curl -X POST "https://your-tenant.authentication.region.hana.ondemand.com/oauth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials&client_id=YOUR_CLIENT_ID&client_secret=YOUR_CLIENT_SECRET"

# Create deployment
curl -X POST "https://api.ai.prod.region.aws.ml.hana.ondemand.com/v2/lm/deployments" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -H "AI-Resource-Group: default" \
  -d '{
    "configurationId": "your-configuration-id",
    "configurationName": "gpt-35-turbo"
  }'
```

## Step 4: Configure Your Environment

Create `.env` file with your SAP AI Core details:

```bash
# SAP AI Core Configuration
SAP_AI_CORE_BASE_URL=https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com
SAP_AI_CORE_CLIENT_ID=your_client_id_from_step2
SAP_AI_CORE_CLIENT_SECRET=your_client_secret_from_step2
SAP_AI_CORE_AUTH_URL=https://your-tenant.authentication.eu-central-1.hana.ondemand.com/oauth/token
SAP_AI_CORE_RESOURCE_GROUP=default
SAP_AI_CORE_DEPLOYMENT_ID=your_deployment_id_from_step3
SAP_AI_CORE_MODEL_NAME=gpt-35-turbo
```

## Step 5: Test Connection

Run the health check:

```bash
python -c "
import asyncio
from sap_ai_core_client import SAPAICoreClient
from dotenv import load_dotenv

load_dotenv()

async def test():
    client = SAPAICoreClient()
    healthy = await client.health_check()
    print(f'SAP AI Core Health: {\"✅ OK\" if healthy else \"❌ Failed\"}')

asyncio.run(test())
"
```

## Common Configuration Examples

### Production Environment (EU Central 1)
```bash
SAP_AI_CORE_BASE_URL=https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com
SAP_AI_CORE_AUTH_URL=https://your-tenant.authentication.eu-central-1.hana.ondemand.com/oauth/token
```

### Production Environment (US East 1)
```bash
SAP_AI_CORE_BASE_URL=https://api.ai.prod.us-east-1.aws.ml.hana.ondemand.com
SAP_AI_CORE_AUTH_URL=https://your-tenant.authentication.us-east-1.hana.ondemand.com/oauth/token
```

## Supported Models

SAP AI Core supports various models depending on your setup:

- **OpenAI Models**: GPT-3.5-turbo, GPT-4, GPT-4-turbo
- **Azure OpenAI**: Same models via Azure
- **Open Source Models**: Llama, Mistral, etc.
- **SAP Models**: Any custom models you've deployed

## Troubleshooting

### Authentication Issues
- Verify client ID and secret are correct
- Check if the auth URL matches your region
- Ensure OAuth client has necessary permissions

### Deployment Issues
- Confirm deployment ID is correct and active
- Check if deployment is in the specified resource group
- Verify the model is fully deployed (not in "PENDING" state)

### Network Issues
- Ensure firewall allows outbound HTTPS to SAP AI Core endpoints
- Check if corporate proxy settings affect requests

### Common Error Codes

| Error Code | Description | Solution |
|------------|-------------|----------|
| 401 | Unauthorized | Check client credentials |
| 403 | Forbidden | Verify resource group access |
| 404 | Not Found | Confirm deployment ID exists |
| 500 | Server Error | Contact SAP Support |

## Security Best Practices

1. **Rotate Credentials**: Regularly rotate client secrets
2. **Least Privilege**: Grant minimum required permissions
3. **Environment Variables**: Never hardcode credentials
4. **Network Security**: Use private endpoints when available
5. **Audit Logging**: Enable and monitor access logs

## Cost Optimization

1. **Right-sizing**: Choose appropriate instance types
2. **Auto-scaling**: Configure based on usage patterns
3. **Monitoring**: Set up alerts for unexpected usage
4. **Resource Management**: Clean up unused deployments

## Next Steps

1. Test the connection with `python sap_ai_core_agent.py`
2. Deploy your first agent using the setup above
3. Explore advanced features like tool integration
4. Set up monitoring and logging for production use

For more detailed information, refer to the [SAP AI Core documentation](https://help.sap.com/docs/AI_CORE).