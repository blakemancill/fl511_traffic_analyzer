import cv2
from config import FRAME_OFFSETS

def extract_frame(cap: cv2.VideoCapture, offset_sec: float):
    cap.set(cv2.CAP_PROP_POS_MSEC, offset_sec * 1000)
    _, frame = cap.read()
    return frame

def motion_score(seg_url: str) -> float | None:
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