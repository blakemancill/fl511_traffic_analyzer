import os
import requests

from config import PUBLIC_NTFY_UUID

def send_ntfy(message: str, image_path: str = None):
    url = f"https://ntfy.sh/{PUBLIC_NTFY_UUID}"
    headers = {"Title": "Traffic Alert"}

    if image_path:
        # Send image as PUT with filename and message in headers
        with open(image_path, "rb") as f:
            headers["Message"] = message
            headers["Filename"] = os.path.basename(image_path)
            response = requests.put(url, data=f, headers=headers)
    else:
        # No file: send plain text POST
        response = requests.post(url, data=message.encode("utf-8"), headers=headers)

    if response.status_code != 200:
        print(f"ntfy error: {response.status_code} - {response.text}")