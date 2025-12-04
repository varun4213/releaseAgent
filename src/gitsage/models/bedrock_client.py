"""AWS Bedrock client for GitSage LLM integration."""

import os
from typing import Any, Dict, Optional
from langchain_aws import ChatBedrock
from langchain_core.language_models.chat_models import BaseChatModel


class BedrockClient:
    """Client for interacting with AWS Bedrock models."""

    def __init__(
        self,
        model_id: str,
        region: str = "us-east-1",
        aws_access_key_id: Optional[str] = None,
        aws_secret_access_key: Optional[str] = None,
        aws_session_token: Optional[str] = None,
    ):
        """Initialize the Bedrock client.

        Args:
            model_id: The Bedrock model ID to use
            region: AWS region (default: us-east-1)
            aws_access_key_id: AWS access key ID
            aws_secret_access_key: AWS secret access key
            aws_session_token: AWS session token (optional)
        """
        self.model_id = model_id
        self.region = region

        # Set AWS credentials from parameters or environment
        os.environ["AWS_ACCESS_KEY_ID"] = aws_access_key_id or os.getenv("AWS_ACCESS_KEY_ID", "")
        os.environ["AWS_SECRET_ACCESS_KEY"] = aws_secret_access_key or os.getenv("AWS_SECRET_ACCESS_KEY", "")
        os.environ["AWS_DEFAULT_REGION"] = region or os.getenv("AWS_DEFAULT_REGION", "us-east-1")
        if aws_session_token:
            os.environ["AWS_SESSION_TOKEN"] = aws_session_token

        # Validate credentials
        if not os.getenv("AWS_ACCESS_KEY_ID"):
            raise ValueError("AWS_ACCESS_KEY_ID is required")
        if not os.getenv("AWS_SECRET_ACCESS_KEY"):
            raise ValueError("AWS_SECRET_ACCESS_KEY is required")

    def get_chat_model(self, **kwargs) -> BaseChatModel:
        """Get a ChatBedrock instance.

        Args:
            **kwargs: Additional arguments to pass to ChatBedrock

        Returns:
            ChatBedrock instance
        """
        # Default configuration for ChatBedrock
        config = {
            "model_id": self.model_id,
            "region_name": self.region,
        }

        # If model_id is an ARN, we need to specify the provider
        if self.model_id.startswith("arn:aws:bedrock"):
            # Extract provider from ARN or use 'anthropic' as default for our test
            if "anthropic" in self.model_id:
                config["provider"] = "anthropic"
            elif "meta" in self.model_id:
                config["provider"] = "meta"
            elif "openai" in self.model_id:
                config["provider"] = "openai"
            else:
                config["provider"] = "anthropic"  # default

        config.update(kwargs)

        return ChatBedrock(**config)

    @staticmethod
    def from_env() -> "BedrockClient":
        """Create a BedrockClient from environment variables.

        Returns:
            BedrockClient instance configured from .env file
        """
        model_id = os.getenv("BEDROCK_MODEL_ID", "openai.gpt-oss-safeguard-120b")
        region = os.getenv("BEDROCK_REGION", "us-east-1")

        return BedrockClient(
            model_id=model_id,
            region=region,
        )


def create_bedrock_llm(
    state: Dict[str, Any],
) -> BaseChatModel:
    """Create a Bedrock LLM from the agent state.

    Args:
        state: Agent state containing configuration

    Returns:
        Configured ChatBedrock instance
    """
    # Get credentials from state or environment
    aws_access_key_id = state.get("aws_access_key_id")
    aws_secret_access_key = state.get("aws_secret_access_key")
    aws_session_token = state.get("aws_session_token")
    model_id = state.get("model", "openai.gpt-oss-safeguard-120b")
    region = state.get("bedrock_region", "us-east-1")

    client = BedrockClient(
        model_id=model_id,
        region=region,
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        aws_session_token=aws_session_token,
    )

    return client.get_chat_model()
