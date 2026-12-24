import json

from notification_engine import send_notifications
from api_engine import get_merchant_balanceDocker 


# Open config.json
with open("config.json", "r") as file:
    config = json.load(file)


# Get the first alert
alert_config = config["alerts"][0]


# Get alert information
alert_id = alert_config["id"]
api_ref = alert_config["api_ref"]

operator = alert_config["threshold"]["operator"]
threshold = alert_config["threshold"]["value"]


# Get merchant balance from API engine
merchant_balance = get_merchant_balance()


# Check whether the API returned a balance
if merchant_balance is None:
    print("Could not retrieve merchant balance.")
    exit()


# Display information
print("Alert ID:", alert_id)
print("API Reference:", api_ref)
print("Merchant Balance:", merchant_balance)
print("Alert Operator:", operator)
print("Alert Threshold:", threshold)


# Check alert condition
alert_triggered = False


if operator == "<" and merchant_balance < threshold:
    alert_triggered = True

elif operator == ">" and merchant_balance > threshold:
    alert_triggered = True

elif operator == "==" and merchant_balance == threshold:
    alert_triggered = True


# Display result
if alert_triggered:

    print("ALERT TRIGGERED!")

    message = (
        f"Alert {alert_id}: "
        f"Merchant balance is {merchant_balance}, "
        f"which is below the threshold of {threshold}."
    )

    send_notifications(alert_id, message)

else:

    print("No alert.")