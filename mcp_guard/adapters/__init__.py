from .openai_adapter import OpenAIAdapter
from .generic_adapter import GenericAdapter

def get_adapter(agent):
    # Simple type check for OpenAI, fallback to generic
    if hasattr(agent, 'chat') and hasattr(agent.chat, 'completions'):
        return OpenAIAdapter()
    return GenericAdapter()