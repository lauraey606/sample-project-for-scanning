# Utility functions

def process_data(data):
    # TODO: Add error handling
    result = data * 2
    return result

def load_config():
    # ISSUE: No config validation
    return {"debug": True, "log_level": "DEBUG"}
