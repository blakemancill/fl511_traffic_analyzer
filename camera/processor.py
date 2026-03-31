import os

from analysis.image import capture_frame
from analysis.status import status
from analysis.video import motion_score
from camera.stream import get_latest_segment_url
from notify.notify import send_ntfy

def sample_camera(name: str, image_id: int, channel_url: str):
    try:
        seg_url = get_latest_segment_url(image_id, channel_url)
        score = motion_score(seg_url)
        if score is None:
            print(f"{name}: failed to read segment")
            return

        status_str = status(score)
        print(f"{name}: {score:.3f} -> {status_str}")

        # Send notification with image for every sample
        img_path = capture_frame(seg_url)
        message = f"{name}: {score:.3f} -> {status_str}"
        send_ntfy(message, image_path=img_path)
        if img_path:
            os.unlink(img_path)
    except Exception as e:
        print(f"{name}: error -> {e}")