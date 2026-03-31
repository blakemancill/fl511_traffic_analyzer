import requests
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
}

def get_latest_segment_url(image_id: int, channel_url: str) -> str:
    fl511 = requests.get(
        "https://fl511.com/Camera/GetVideoUrl",
        params={"imageId": image_id, "_": int(time.time() * 1000)},
        headers={"Referer": "https://fl511.com/"}
    ).json()

    token_qs = requests.post(
        "https://divas.cloud/VDS-API/SecureTokenUri/GetSecureTokenUriBySourceId",
        json=fl511
    ).text.strip().strip('"')

    playlist = requests.get(
        f"{channel_url}/xflow.m3u8{token_qs}",
        headers=HEADERS
    ).text

    segments = [l for l in playlist.splitlines() if ".ts" in l]
    if not segments:
        raise ValueError("No .ts segments found in playlist")

    filename = segments[-1].split("?")[0]
    return f"{channel_url}/{filename}{token_qs}"