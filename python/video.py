"""视频：先提交任务，再轮询直到 succeeded。"""
import os
import time

import httpx

API_KEY = os.environ["AISOUI_API_KEY"]
BASE = "https://api.aisoui.com/v1/videos/generations"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

submit = httpx.post(
    BASE,
    headers=HEADERS,
    json={
        "model": "minimax-h3-highspeed",
        "prompt": "无人机航拍日落时的海岸线，电影感",
        "duration_seconds": 6,
        "aspect_ratio": "16:9",
    },
    timeout=60.0,
)
submit.raise_for_status()
task_id = submit.json()["id"]
print("task", task_id)

for _ in range(60):
    poll = httpx.get(f"{BASE}/{task_id}", headers=HEADERS, timeout=60.0)
    poll.raise_for_status()
    body = poll.json()
    status = body.get("status")
    print("status", status, "progress", body.get("progress"))
    if status == "succeeded":
        print("url", body["video"]["url"])
        break
    if status == "failed":
        raise SystemExit(body.get("error") or body)
    time.sleep(5)
else:
    raise SystemExit("timeout waiting for video")
