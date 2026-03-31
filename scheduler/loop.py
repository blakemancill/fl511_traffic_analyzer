import time
import datetime
from config import TARGET_TIMES, TOLERANCE_MINUTES, COOLDOWN_MINUTES, POLL_INTERVAL

def run_scheduler(callback):
    last_sent = {}
    tolerance_sec = TOLERANCE_MINUTES * 60
    cooldown_sec = COOLDOWN_MINUTES * 60

    while True:
        now = datetime.datetime.now()
        should_run = False

        for idx, (hour, minute) in enumerate(TARGET_TIMES):
            target_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if abs((now - target_time).total_seconds()) <= tolerance_sec:
                if idx not in last_sent or (now - last_sent[idx]).total_seconds() > cooldown_sec:
                    should_run = True
                    last_sent[idx] = now
                    break

        if should_run:
            print(f"{now.strftime('%Y-%m-%d %H:%M:%S')}: Running scheduled sample")
            callback()
        else:
            print(f"{now.strftime('%Y-%m-%d %H:%M:%S')}: Outside target windows or on cooldown")

        time.sleep(POLL_INTERVAL)