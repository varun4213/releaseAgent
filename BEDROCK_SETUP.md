# GitSage with AWS Bedrock - Setup Guide

## Overview

GitSage has been successfully configured to use AWS Bedrock for AI-powered release note generation. This guide explains how to set up and use the system with various Bedrock models.

## Architecture Changes

### What Changed from Groq to Bedrock

1. **Dependencies Updated**: Removed `langchain-groq`, added `langchain-aws` and `boto3`
2. **New Configuration**: Created `.env` file with AWS credentials
3. **New Bedrock Client**: Added `src/gitsage/models/bedrock_client.py` for AWS integration
4. **Updated Workflow**: Modified `src/gitsage/workflow.py` to use AWS credentials instead of Groq API key
5. **State Management**: Updated `src/gitsage/models/state.py` to handle AWS credentials
6. **Node Updates**: Updated all LLM-using nodes to use the new Bedrock client

## Configuration Files

### `.env` File

```bash
# AWS Bedrock Configuration
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-access-key
AWS_DEFAULT_REGION=us-east-1

# Bedrock Model Configuration
BEDROCK_MODEL_ID=arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0
BEDROCK_REGION=us-east-1
```

### Available Models

Here are tested model configurations:

#### Meta Llama Models (Recommended for most users)
- **Llama 3.1 8B**: `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-8b-instruct-v1:0`
- **Llama 3.1 70B**: `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-70b-instruct-v1:0`
- **Llama 3.2 3B**: `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-2-3b-instruct-v1:0`

#### Anthropic Claude Models
- **Claude 3.5 Sonnet**: `arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.anthropic.claude-3-5-sonnet-20241022-v2:0`
- **Claude Opus 4.5**: `arn:aws:bedrock:us-east-1:557690592597:inference-profile/global.anthropic.claude-opus-4-5-20251101-v1:0`

#### OpenAI Models (if available to your account)
- **GPT OSS 120B**: `openai.gpt-oss-safeguard-120b`
- **GPT OSS 20B**: `openai.gpt-oss-20b-1:0`

**Note**: Model availability depends on your AWS account permissions. Some models require special access or different inference profiles.

## Usage Examples

### Basic Usage
```bash
# Analyze current repository
uv run python src/gitsage/workflow.py

# Analyze specific repository
uv run python src/gitsage/workflow.py --repo-path /path/to/your/repo
```

### Advanced Usage
```bash
# With custom model and output directory
uv run python src/gitsage/workflow.py \
  --repo-path /path/to/repo \
  --model arn:aws:bedrock:us-east-1:557690592597:inference-profile/us.meta.llama3-1-70b-instruct-v1:0 \
  --output-dir my_release_notes \
  --region us-east-1 \
  --verbose
```

### Using Your OpenAI Model

If you have access to the `openai.gpt-oss-safeguard-120b` model:

```bash
uv run python src/gitsage/workflow.py \
  --repo-path /path/to/repo \
  --model openai.gpt-oss-safeguard-120b \
  --region us-east-1 \
  --verbose
```

## Troubleshooting

### Common Issues

#### 1. "Provider openai model does not support chat"
**Cause**: Model ID format issue
**Solution**: Use full inference profile ARN instead of model ID

#### 2. "Access to this model is not available for channel program accounts"
**Cause**: Account doesn't have access to the model
**Solution**: Use Meta Llama models which are more widely available

#### 3. "Model provider should be supplied when passing a model ARN"
**Cause**: Need to specify provider for ARN-based model IDs
**Solution**: The application automatically detects provider from ARN

#### 4. "Invalid credentials"
**Cause**: AWS credentials not set or incorrect
**Solution**: Verify your `.env` file has correct AWS credentials

### Checking Available Models

Run this script to see what models are available to your account:

```python
import boto3
import os

os.environ['AWS_ACCESS_KEY_ID'] = 'your-key'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'your-secret'
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'

bedrock = boto3.client('bedrock', region_name='us-east-1')
response = bedrock.list_inference_profiles()
for profile in response.get('inferenceProfileSummaries', []):
    print(profile['inferenceProfileArn'])
```

## Model Comparison

### Performance vs. Cost Trade-offs

| Model | Size | Speed | Quality | Cost |
|-------|------|-------|---------|------|
| Llama 3.2 3B | Small | Fast | Good | Low |
| Llama 3.1 8B | Medium | Fast | Very Good | Low |
| Llama 3.1 70B | Large | Slow | Excellent | High |
| Claude 3.5 Sonnet | Large | Medium | Excellent | High |

### Recommendations

- **For Development/Testing**: Use `meta.llama3-2-3b-instruct-v1:0` (fast, cost-effective)
- **For Production**: Use `meta.llama3-1-8b-instruct-v1:0` (good balance)
- **For High Quality**: Use `anthropic.claude-3-5-sonnet-20241022-v2:0` (if available)

## AWS Bedrock Pricing

AWS Bedrock pricing varies by model and usage:
- **On-demand pricing**: Pay per token processed
- **Provisioned throughput**: Reserved capacity for consistent performance

Check the [AWS Bedrock pricing page](https://aws.amazon.com/bedrock/pricing/) for current rates.

## Security Best Practices

1. **Never commit `.env` file** to version control
2. **Use IAM roles** when possible instead of access keys
3. **Rotate credentials** regularly
4. **Limit permissions** to only what's needed
5. **Use AWS Session Tokens** for temporary credentials

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Verify your AWS credentials and permissions
3. Ensure the model is available in your region
4. Check the [AWS Bedrock documentation](https://docs.aws.amazon.com/bedrock/)

## Migration from Groq

If you're migrating from Groq-based GitSage:

1. **Update environment**: Replace `GROQ_API_KEY` with AWS credentials
2. **Update model**: Use Bedrock model ARNs instead of Groq model names
3. **Install dependencies**: Run `uv sync` to get new dependencies
4. **Test configuration**: Run a basic analysis to verify setup

The core functionality remains the same - GitSage still analyzes your Git commits and generates release notes, but now uses AWS Bedrock as the LLM provider.
