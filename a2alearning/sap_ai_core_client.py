#!/usr/bin/env python3
"""
SAP AI Core Client for ADK Integration

This module provides a client wrapper for connecting to SAP AI Core
and integrating it with Google ADK agents.
"""

import os
import jwt
import json
import time
import requests
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta

class SAPAICoreClient:
    """Client for interacting with SAP AI Core services."""

    def __init__(
        self,
        base_url: str = None,
        client_id: str = None,
        client_secret: str = None,
        auth_url: str = None,
        resource_group: str = "default"
    ):
        """Initialize the SAP AI Core client."""
        self.base_url = base_url or os.getenv("SAP_AI_CORE_BASE_URL")
        self.client_id = client_id or os.getenv("SAP_AI_CORE_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("SAP_AI_CORE_CLIENT_SECRET")
        self.auth_url = auth_url or os.getenv("SAP_AI_CORE_AUTH_URL")
        self.resource_group = resource_group or os.getenv("SAP_AI_CORE_RESOURCE_GROUP", "default")

        self.access_token = None
        self.token_expires_at = None

        # Validate required configuration
        if not all([self.base_url, self.client_id, self.client_secret, self.auth_url]):
            raise ValueError("Missing required SAP AI Core configuration. Please check your environment variables.")

    async def get_access_token(self) -> str:
        """Get or refresh the OAuth access token."""
        if self.access_token and self.token_expires_at and datetime.now() < self.token_expires_at:
            return self.access_token

        # Request new token
        token_data = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }

        try:
            response = requests.post(
                self.auth_url,
                data=token_data,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            )
            response.raise_for_status()

            token_info = response.json()
            self.access_token = token_info["access_token"]
            expires_in = token_info.get("expires_in", 3600)  # Default to 1 hour
            self.token_expires_at = datetime.now() + timedelta(seconds=expires_in - 300)  # Refresh 5 min early

            return self.access_token

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to obtain access token: {str(e)}")

    async def get_headers(self) -> Dict[str, str]:
        """Get authentication headers for API requests."""
        token = await self.get_access_token()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "AI-Resource-Group": self.resource_group
        }

    async def list_deployments(self) -> List[Dict[str, Any]]:
        """List all available deployments."""
        try:
            headers = await self.get_headers()
            url = f"{self.base_url}/v2/lm/deployments"

            response = requests.get(url, headers=headers)
            response.raise_for_status()

            return response.json().get("resources", [])

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to list deployments: {str(e)}")

    async def get_deployment_info(self, deployment_id: str) -> Dict[str, Any]:
        """Get information about a specific deployment."""
        try:
            headers = await self.get_headers()
            url = f"{self.base_url}/v2/lm/deployments/{deployment_id}"

            response = requests.get(url, headers=headers)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get deployment info: {str(e)}")

    async def chat_completion(
        self,
        deployment_id: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1000,
        **kwargs
    ) -> Dict[str, Any]:
        """Send a chat completion request to SAP AI Core."""
        try:
            headers = await self.get_headers()
            url = f"{self.base_url}/v2/inference/deployments/{deployment_id}/chat/completions"

            payload = {
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                **kwargs
            }

            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to send chat completion request: {str(e)}")

    async def completion(
        self,
        deployment_id: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 1000,
        **kwargs
    ) -> Dict[str, Any]:
        """Send a text completion request to SAP AI Core."""
        try:
            headers = await self.get_headers()
            url = f"{self.base_url}/v2/inference/deployments/{deployment_id}/completions"

            payload = {
                "prompt": prompt,
                "temperature": temperature,
                "max_tokens": max_tokens,
                **kwargs
            }

            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to send completion request: {str(e)}")

    async def health_check(self) -> bool:
        """Check if the SAP AI Core service is accessible."""
        try:
            headers = await self.get_headers()
            url = f"{self.base_url}/v2/lm/deployments"

            response = requests.get(url, headers=headers, timeout=10)
            return response.status_code == 200

        except:
            return False


class SAPAICoreModel:
    """ADK-compatible model wrapper for SAP AI Core."""

    def __init__(
        self,
        deployment_id: str = None,
        model_name: str = "gpt-35-turbo",
        temperature: float = 0.7,
        max_tokens: int = 1000,
        client: SAPAICoreClient = None
    ):
        """Initialize the SAP AI Core model wrapper."""
        self.deployment_id = deployment_id or os.getenv("SAP_AI_CORE_DEPLOYMENT_ID")
        self.model_name = model_name or os.getenv("SAP_AI_CORE_MODEL_NAME", "gpt-35-turbo")
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.client = client or SAPAICoreClient()

        if not self.deployment_id:
            raise ValueError("SAP AI Core deployment ID is required")

    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate text using the SAP AI Core model."""
        try:
            # For chat models, convert prompt to messages format
            if "chat" in self.model_name.lower() or "gpt" in self.model_name.lower():
                messages = [{"role": "user", "content": prompt}]
                response = await self.client.chat_completion(
                    deployment_id=self.deployment_id,
                    messages=messages,
                    temperature=kwargs.get("temperature", self.temperature),
                    max_tokens=kwargs.get("max_tokens", self.max_tokens)
                )

                if "choices" in response and len(response["choices"]) > 0:
                    return response["choices"][0]["message"]["content"]
                else:
                    return "No response generated"
            else:
                # For completion models
                response = await self.client.completion(
                    deployment_id=self.deployment_id,
                    prompt=prompt,
                    temperature=kwargs.get("temperature", self.temperature),
                    max_tokens=kwargs.get("max_tokens", self.max_tokens)
                )

                if "choices" in response and len(response["choices"]) > 0:
                    return response["choices"][0]["text"]
                else:
                    return "No response generated"

        except Exception as e:
            return f"Error generating response: {str(e)}"

    async def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Chat using the SAP AI Core model."""
        try:
            response = await self.client.chat_completion(
                deployment_id=self.deployment_id,
                messages=messages,
                temperature=kwargs.get("temperature", self.temperature),
                max_tokens=kwargs.get("max_tokens", self.max_tokens)
            )

            if "choices" in response and len(response["choices"]) > 0:
                return response["choices"][0]["message"]["content"]
            else:
                return "No response generated"

        except Exception as e:
            return f"Error in chat: {str(e)}"

    def __str__(self) -> str:
        return f"SAPAICoreModel(deployment_id={self.deployment_id}, model={self.model_name})"