import enum
import os
import time
import requests

from dotenv import load_dotenv

from jenkins import BuildStatus, SUCCESS_STATUS, FAILURE_STATUS, UNSTABLE_STATUS, get_builds, get_build_status
from leds import update_blinkt

load_dotenv()  # reads variables from a .env file and sets them in os.environ

POLL_INTERVAL = 10  # seconds


class StatusColours(enum.Enum):
    COLOUR_PENDING = (0, 0, 255)  # Blue
    COLOUR_SUCCESS = (0, 255, 0)  # Green
    COLOUR_FAILED = (255, 0, 0)  # Red
    COLOUR_UNKNOWN = (128, 128, 128)  # Grey
    COLOUR_OFF = (0, 0, 0)  # Off


def status_to_color(status: BuildStatus) -> StatusColours:
    if status.building:
        return StatusColours.COLOUR_PENDING

    if status.result == SUCCESS_STATUS:
        return StatusColours.COLOUR_SUCCESS
    elif status.result == FAILURE_STATUS:
        return StatusColours.COLOUR_FAILED
    elif status.result == UNSTABLE_STATUS:
        return StatusColours.COLOUR_FAILED
    else:
        return StatusColours.COLOUR_UNKNOWN


def main():
    load_dotenv()  # reads variables from a .env file and sets them in os.environ
    while True:
        jenkins_url = os.environ["JENKINS_URL"]
        jenkins_token = os.environ["JENKINS_TOKEN"]
        jenkins_user = os.environ["JENKINS_USER"]
        builds = get_builds(jenkins_url, jenkins_user, jenkins_token)
        build_statuses = []
        for build in builds:
            build_data = get_build_status(build["url"], jenkins_user, jenkins_token)
            build_statuses.append(build_data)
            print(f"Build {build['number']}, Building: {build_data.building}, Result: {build_data.result}")

        # Update the LEDs based on build statuses
        statuses = [status_to_color(status).value for status in build_statuses]
        print("LED Statuses:", statuses)
        update_blinkt(statuses)

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
