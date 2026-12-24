

import json
import requests

def send_sms(recipient, gateway, message):

    payload = {
        "to": recipient,
        "message": message
    }

    try:
        response = requests.post(
            gateway,
            json=payload,
            timeout=15
        )

        print("SMS API Status Code:", response.status_code)

        if response.ok:
            print("SMS API request successful")

            try:
                print("SMS API Response:", response.json())
            except ValueError:
                print("SMS API returned non-JSON data:")
                print(response.text)

        else:
            print("SMS API request failed")
            print("Response:", response.text)

    except requests.exceptions.Timeout:
        print("SMS API request timed out")

    except requests.exceptions.RequestException as error:
        print("SMS API connection error:", error)


def send_notifications(alert_id, message):

    # Open config.json
    with open("config.json", "r") as file:
        config = json.load(file)

    # Get the first alert configuration
    alert_config = config["alerts"][0]

    # Get notification channels
    channels = alert_config["channels"]

    print()
    print("========== NOTIFICATION ENGINE ==========")
    print("Alert ID:", alert_id)
    print("Message:", message)

    # SMS notification
    if "sms" in channels:

        sms_config = channels["sms"]

        recipient = sms_config["recipient"]
        gateway = sms_config["api_gateway"]

        print()
        print("SMS notification")
        print("Recipient:", recipient)
        print("Gateway:", gateway)
        print("Message:", message)

    # Email notification
    if "smtp" in channels:

        smtp_config = channels["smtp"]

        recipient = smtp_config["recipient"]

        print()
        print("Email notification")
        print("Recipient:", recipient)
        print("Message:", message)
    return send_notifications
    print()
    print("========== END NOTIFICATION ==========")