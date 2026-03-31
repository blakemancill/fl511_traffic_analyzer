import tempfile

import cv2

from analysis.video import extract_frame

def capture_frame(seg_url: str, offset_sec: float = 1.0) -> str | None:
    """Save a frame from the segment to a temporary file and return its path."""
    from analysis.video import suppress_stderr
    with suppress_stderr():
        cap = cv2.VideoCapture(seg_url)
        if not cap.isOpened():
            return None
        frame = extract_frame(cap, offset_sec)
        cap.release()
        if frame is None:
            return None
        tmp = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
        cv2.imwrite(tmp.name, frame)
        return tmp.name