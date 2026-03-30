# llm-azure-embeddings

[LLM](https://llm.datasette.io/) plugin for Azure OpenAI embedding models.

Supports Azure's OpenAI-compatible `/openai/v1/` endpoint (Microsoft Foundry) with API key authentication.

## Installation

```bash
llm install git+https://github.com/c0ffee0wl/llm-azure-embeddings
```

## Configuration

### 1. Set your API key

```bash
llm keys set azure
```

### 2. Create the models configuration

Create `~/.config/io.datasette.llm/azure-embeddings-models.yaml`:

```yaml
- model_id: azure/text-embedding-3-small
  model_name: text-embedding-3-small
  api_base: https://YOUR_RESOURCE.cognitiveservices.azure.com/openai/v1/
  api_key_name: azure
  aliases:
    - azure-3-small

- model_id: azure/text-embedding-3-large
  model_name: text-embedding-3-large
  api_base: https://YOUR_RESOURCE.cognitiveservices.azure.com/openai/v1/
  api_key_name: azure
  aliases:
    - azure-3-large
```

See `azure-embeddings-models.yaml.example` for more examples including reduced-dimension variants.

**Fields:**

| Field | Required | Description |
|-------|----------|-------------|
| `model_id` | Yes | How you reference the model in llm commands |
| `model_name` | Yes | Must match your Azure deployment name exactly |
| `api_base` | Yes | Azure endpoint URL with `/openai/v1/` suffix |
| `api_key_name` | No | Key name for `llm keys set` (default: `azure`) |
| `dimensions` | No | Custom dimension size (text-embedding-3-* only) |
| `aliases` | No | List of shorthand names |

## Usage

```bash
# Embed text
llm embed -m azure/text-embedding-3-small -c "Hello world"

# Set as default embedding model
llm embed-models default azure/text-embedding-3-small

# Embed content into a collection
cat document.txt | llm embed -m azure/text-embedding-3-small -i doc1 -d mydata.db

# Batch embed
llm embed-multi mydata -m azure/text-embedding-3-small --files . '*.txt' -d mydata.db

# Find similar
llm similar mydata -c "search query" -d mydata.db
```

## Supported endpoint formats

The plugin works with any Azure OpenAI-compatible endpoint:

| Endpoint | URL format |
|----------|-----------|
| Microsoft Foundry | `https://<resource>.cognitiveservices.azure.com/openai/v1/` |
| Azure OpenAI | `https://<resource>.openai.azure.com/openai/v1/` |

The `/openai/v1/` suffix is required.

## Supported models

Any embedding model deployed on your Azure resource. Common models:

- `text-embedding-3-small` (1536 dimensions, cheapest)
- `text-embedding-3-large` (3072 dimensions, most capable)
- `text-embedding-ada-002` (1536 dimensions, legacy)
