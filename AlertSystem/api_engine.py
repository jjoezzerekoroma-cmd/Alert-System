
import json
import requests


def get_merchant_balance():
    """Retrieve the real merchant balance from MerchantBalanceAPI."""

    # Load the alert configuration.
    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    api_config = config["apis"]["merchant_balance"]
    alert_config = config["alerts"][0]

    url = api_config["url"]
    method = api_config.get("method", "GET").upper()
    headers = api_config.get("headers", {})
    account_id = alert_config["params"]["account_id"]

    # Insert the account ID if the URL contains {account_id}.
    url = url.format(account_id=account_id)

    try:
        if method == "GET":
            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )
        elif method == "POST":
            response = requests.post(
                url,
                headers=headers,
                timeout=10
            )
        else:
            print("Unsupported API method:", method)
            return None

        response.raise_for_status()
        result = response.json()

        # Read the balance from the actual API response.
        balance = result["data"]["balance"]

        print("MerchantBalanceAPI connection successful.")
        print("Account ID:", result["data"]["account_id"])
        print("Merchant:", result["data"]["merchant_name"])
        print("Currency:", result["data"]["currency"])
        print("Balance:", balance)

        return float(balance)

    except requests.RequestException as error:
        print("API request failed:", error)
        return None

    except (ValueError, KeyError, TypeError) as error:
        print("Could not read the API response:", error)
        return None
