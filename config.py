CAMERAS = {
    "I-95 @ MM 322.3": {
        "image_id": 1740,
        "channel_url": "https://dis-se11.divas.cloud:8200/chan-9579_h"
    },
    "I-95 @ MM 318.3": {
        "image_id": 1250,
        "channel_url": "https://dis-se12.divas.cloud:8200/chan-1017_h"
    },
}

POLL_INTERVAL = 300         #seconds between samples
FRAME_OFFSETS = (1, 10)     #seconds into segment to extract frames

PUBLIC_NTFY_UUID = "5eecbbe1-fc4d-4997-ac90-c2ea854ce1e5"

THRESHOLDS = {
    "gridlock": 0.008,
    "heavy":    0.015,
    "moderate": 0.025,
}

# Scheduling
TARGET_TIMES = [(14, 0), (23, 0), (20, 0)]
TOLERANCE_MINUTES = 5
COOLDOWN_MINUTES = 15 