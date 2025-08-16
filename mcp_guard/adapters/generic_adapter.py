class GenericAdapter:
    def patch(self, agent, api_key=None, config=None):
        # No-op for unknown agent types (future: introspect MCP methods)
        pass