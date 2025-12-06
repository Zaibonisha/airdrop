# Demo integrations for the worker
def triggerAllAutomations(data):
    print("🚀 Automations triggered:", {
        "make": {"status": 200, "data": "demo response"},
        "zapier": {"status": 200, "data": "demo response"},
        "n8n": {"status": 200, "data": "demo response"},
        "monday": {"status": 200, "data": "demo response"},
        "discord": {"status": 200, "data": "demo response"},
        "telegram": {"status": "demo sent"}
    })
    return True
