from config import CAMERAS
from camera.processor import sample_camera
from scheduler.loop import run_scheduler

def sample_all_cameras():
    for name, cfg in CAMERAS.items():
        sample_camera(name, cfg["image_id"], cfg["channel_url"])

if __name__ == "__main__":
    try:
        run_scheduler(sample_all_cameras)
    except KeyboardInterrupt:
        print("Stopped")