import os
import requests
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

WEBHOOKS = {
    "make": os.getenv("MAKE_WEBHOOK_URL"),
    "zapier": os.getenv("ZAPIER_WEBHOOK_URL"),
    "n8n": os.getenv("N8N_WEBHOOK_URL"),
    "monday": os.getenv("MONDAY_WEBHOOK_URL")
}

def trigger_integrations(wallet: str, amount: float):
    """
    Trigger all configured webhooks with wallet and amount.
    
    Args:
        wallet (str): Wallet name or address
        amount (float): Wallet amount
    Returns:
        dict: Results for each webhook
    """
    payload = {
        "wallet": wallet,
        "amount": amount
    }
    
    results = {}
    
    for service, url in WEBHOOKS.items():
        if not url:
            results[service] = {"error": "Webhook URL not configured"}
            continue
        try:
            response = requests.post(url, json=payload)
            results[service] = {
                "status_code": response.status_code,
                "response": response.text
            }
        except Exception as e:
            results[service] = {"error": str(e)}
    
    return results

# Example usage
if __name__ == "__main__":
    wallet_name = "Bitcoin Wallet"
    wallet_amount = 1.234
    result = trigger_integrations(wallet_name, wallet_amount)
    print(result)
