WEBHOOK_URL = "URL"

data = {
    "content": "This is a test message to check Discord Webhook!!!"
}

response = requests.post(WEBHOOK_URL, json=data)

if response.status_code == 204:
    print("Message sent successfully!")
else:
    print(f"Failed to send message. Status code: {response.status_code}")
    print("Response:", response.text)
