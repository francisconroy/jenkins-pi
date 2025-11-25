import time
import requests
from blinkt import set_pixel, show, clear, set_brightness

JENKINS_URL = "http://your-jenkins-url/job/your-job/api/json?tree=builds[result]"
POLL_INTERVAL = 10  # seconds
NUM_LEDS = 8  # Blinkt has 8 LEDs

# Status colors
COLOR_PENDING = (0, 0, 255)   # Blue
COLOR_SUCCESS = (0, 255, 0)   # Green
COLOR_FAILED = (255, 0, 0)    # Red
COLOR_UNKNOWN = (128, 128, 128) # Gray

def get_build_statuses(url, count):
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        builds = data.get("builds", [])
        statuses = []
        for build in builds[:count]:
            result = build.get("result")
            if result is None:
                statuses.append("PENDING")
            elif result == "SUCCESS":
                statuses.append("SUCCESS")
            elif result == "FAILURE":
                statuses.append("FAILURE")
            else:
                statuses.append("UNKNOWN")
        return statuses
    except Exception as e:
        print(f"Error fetching Jenkins data: {e}")
        return ["UNKNOWN"] * count

def status_to_color(status):
    if status == "PENDING":
        return COLOR_PENDING
    elif status == "SUCCESS":
        return COLOR_SUCCESS
    elif status == "FAILURE":
        return COLOR_FAILED
    else:
        return COLOR_UNKNOWN

def update_blinkt(statuses):
    clear()
    for i, status in enumerate(statuses):
        r, g, b = status_to_color(status)
        set_pixel(i, r, g, b)
    show()

def main():
    set_brightness(0.2)
    while True:
        statuses = get_build_statuses(JENKINS_URL, NUM_LEDS)
        update_blinkt(statuses)
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()