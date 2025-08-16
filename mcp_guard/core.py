from .adapters import get_adapter

# Main protect function

def protect(agent, api_key=None, config=None):
    """
    Protects the given agent by applying zero-trust runtime security patches.
    Args:
        agent: The MCP-based agent instance (OpenAI, Anthropic, LangChain, etc.)
        api_key: Optional API key for dashboard/alerts
        config: Optional dict for compliance, custom rules, etc.
    Returns:
        The same agent object, now protected.
    """
    adapter = get_adapter(agent)
    adapter.patch(agent, api_key=api_key, config=config)
    return agent