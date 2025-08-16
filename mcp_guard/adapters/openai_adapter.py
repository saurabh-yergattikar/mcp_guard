from ..interceptor import patch_method

class OpenAIAdapter:
    def patch(self, agent, api_key=None, config=None):
        # Import hooks at patch time for testability
        from .. import security
        if hasattr(agent, 'chat') and hasattr(agent.chat, 'completions') and hasattr(agent.chat.completions, 'create'):
            patch_method(agent.chat.completions, 'create', security.pre_hook, security.post_hook)