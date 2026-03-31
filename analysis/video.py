import contextlib
import os
import sys

import cv2
from config import FRAME_OFFSETS

@contextlib.contextmanager
def suppress_stderr():
    """Temporarily redirect stderr to os.devnull."""
    stderr_fd = sys.stderr.fileno()
    saved_stderr = os.dup(stderr_fd)
    devnull_fd = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull_fd, stderr_fd)
    try:
        yield
    finally:
        os.dup2(saved_stderr, stderr_fd)
        os.close(devnull_fd)
        os.close(saved_stderr)

def extract_frame(cap: cv2.VideoCapture, offset_sec: float):
    cap.set(cv2.CAP_PROP_POS_MSEC, offset_sec * 1000)
    _, frame = cap.read()
    return frame

def motion_score(seg_url: str) -> float | None:
    with suppress_stderr():
        cap = cv2.VideoCapture(seg_url)
        if not cap.isOpened():
            return None
        f1 = extract_frame(cap, FRAME_OFFSETS[0])
        f2 = extract_frame(cap, FRAME_OFFSETS[1])
        cap.release()
    if f1 is None or f2 is None:
        return None
    g1 = cv2.cvtColor(f1, cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(f2, cv2.COLOR_BGR2GRAY)
    diff = cv2.absdiff(g1, g2)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    return thresh.sum() / thresh.size / 255