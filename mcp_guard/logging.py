def log_event(event_type, details):
    print(f"[MCPGuard][{event_type}] {details}")
    try:
        from .dashboard import log_dashboard_event
        log_dashboard_event(event_type, details)
    except ImportError:
        pass