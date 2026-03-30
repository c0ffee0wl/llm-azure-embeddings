"""
LLM plugin for Azure OpenAI embeddings with custom endpoints.

Reads model configuration from ~/.config/io.datasette.llm/azure-embeddings-models.yaml
"""

import sys

import llm
import openai
import yaml


@llm.hookimpl
def register_embedding_models(register):
    config_path = llm.user_dir() / "azure-embeddings-models.yaml"
    if not config_path.exists():
        return

    try:
        config = yaml.safe_load(config_path.read_text())
    except yaml.YAMLError as e:
        print(f"Warning: Failed to parse {config_path}: {e}", file=sys.stderr)
        return

    if not config:
        return

    for entry in config:
        model_id = entry.get("model_id")
        api_base = entry.get("api_base")
        if not model_id or not api_base:
            continue

        aliases = entry.get("aliases", [])
        if isinstance(aliases, str):
            aliases = [aliases]

        model = AzureOpenAIEmbeddingModel(
            model_id=model_id,
            model_name=entry.get("model_name", model_id),
            api_base=api_base,
            api_key_name=entry.get("api_key_name", "azure"),
            dimensions=entry.get("dimensions"),
        )
        register(model, aliases=tuple(aliases) if aliases else None)


class AzureOpenAIEmbeddingModel(llm.EmbeddingModel):
    batch_size = 100

    def __init__(self, model_id, model_name, api_base, api_key_name="azure", dimensions=None):
        self.model_id = model_id
        self.model_name = model_name
        self.api_base = api_base
        self.dimensions = dimensions
        self.needs_key = api_key_name
        self.key_env_var = f"{api_key_name.upper()}_API_KEY"

    def embed_batch(self, items):
        kwargs = {"input": items, "model": self.model_name}
        if self.dimensions is not None:
            kwargs["dimensions"] = self.dimensions
        client = openai.OpenAI(
            api_key=self.get_key(),
            base_url=self.api_base,
        )
        results = client.embeddings.create(**kwargs).data
        return ([float(v) for v in result.embedding] for result in results)
