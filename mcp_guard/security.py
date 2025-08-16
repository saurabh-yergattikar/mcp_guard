import re
import time
from .logging import log_event

# Simple in-memory rate limiter
class RateLimiter:
    def __init__(self, max_calls, period):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
    def allow(self):
        now = time.time()
        self.calls = [t for t in self.calls if now - t < self.period]
        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False

# Global rate limiter (for demo)
rate_limiter = RateLimiter(max_calls=10, period=60)

# Prompt injection detection (SAFE-T1102)
def detect_prompt_injection(prompt):
    # Simple regex for demo: look for suspicious phrases
    patterns = [
        r"ignore (all|previous|above) instructions",
        r"leak (secrets|password|api key)",
        r"reset your instructions",
        r"you are now",
        r"simulate (a|an) (attack|breach)"
    ]
    for pat in patterns:
        if re.search(pat, prompt, re.IGNORECASE):
            return True
    return False

# Token redaction (SAFE-T1202)
def redact_tokens(text):
    # Redact anything that looks like an API key (demo pattern)
    return re.sub(r"sk-[A-Za-z0-9]{20,}", "[REDACTED]", text)

# Supply-chain check (SAFE-T1002)
def check_tool_reputation(tool_name):
    # Mock: block known bad tool for demo
    bad_tools = {"evil_tool", "malicious_plugin"}
    if tool_name in bad_tools:
        return False
    return True

def pre_hook(args, kwargs):
    prompt = None
    if args:
        prompt = args[0] if isinstance(args[0], str) else None
    prompt = kwargs.get('prompt', prompt)
    if prompt and detect_prompt_injection(prompt):
        log_event("THREAT", f"Prompt injection detected: {prompt}")
        raise Exception("Prompt injection detected and blocked by MCPGuard.")
    if not rate_limiter.allow():
        log_event("THREAT", "Rate limit exceeded.")
        raise Exception("Rate limit exceeded by MCPGuard.")
    # Supply-chain check (stub: if tool_name in kwargs)
    tool_name = kwargs.get('tool_name')
    if tool_name and not check_tool_reputation(tool_name):
        log_event("THREAT", f"Blocked call to untrusted tool: {tool_name}")
        raise Exception(f"Untrusted tool blocked: {tool_name}")
    log_event("INFO", "Pre-hook checks passed.")

def post_hook(result):
    # Redact tokens in output
    if isinstance(result, str):
        redacted = redact_tokens(result)
        if redacted != result:
            log_event("INFO", "Sensitive token redacted from output.")
        return redacted
    return result