import time
import requests


from dotenv import load_dotenv

load_dotenv()  # reads variables from a .env file and sets them in os.environ

POLL_INTERVAL = 10  # seconds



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





def main():
    set_brightness(0.2)
    while True:
        statuses = get_build_statuses(JENKINS_URL, NUM_LEDS)
        update_blinkt(statuses)
        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
