import mcp_guard
import pytest

class DummyCompletions:
    def create(self, prompt):
        return f"Echo: {prompt}"

class DummyChat:
    def __init__(self):
        self.completions = DummyCompletions()

class DummyAgent:
    def __init__(self):
        self.chat = DummyChat()

def test_patch_and_hooks(monkeypatch):
    agent = DummyAgent()
    events = []
    def fake_pre_hook(args, kwargs):
        events.append('pre')
    def fake_post_hook(result):
        events.append('post')
        return result
    monkeypatch.setattr('mcp_guard.security.pre_hook', fake_pre_hook)
    monkeypatch.setattr('mcp_guard.security.post_hook', fake_post_hook)
    mcp_guard.protect(agent)
    agent.chat.completions.create("test")
    assert events == ['pre', 'post']