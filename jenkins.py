import dataclasses
import os
from urllib.parse import urljoin

import requests

from dotenv import load_dotenv

load_dotenv()  # reads variables from a .env file and sets them in os.environ

jobs_path = "api/json?pretty=true"
api_suffix = "api/json?pretty=true"


def get_builds(jenkins_url, jenkins_user, jenkins_token):
    try:
        resp = requests.get(urljoin(jenkins_url, jobs_path), timeout=5, auth=(jenkins_user, jenkins_token),
                            verify=False)
        resp.raise_for_status()
        data = resp.json()
        return data.get("builds", [])
    except Exception as e:
        print(f"Error fetching Jenkins data: {e}")
        return []


SUCCESS_STATUS = "SUCCESS"
FAILURE_STATUS = "FAILURE"
UNSTABLE_STATUS = "UNSTABLE"


@dataclasses.dataclass()
class BuildStatus:
    building: bool
    result: str | None


def get_build_status(build_url, jenkins_user, jenkins_token) -> BuildStatus | None:
    try:
        resp = requests.get(urljoin(build_url, api_suffix), auth=(jenkins_user, jenkins_token), verify=False)
        resp.raise_for_status()
        build_data = resp.json()
        building = build_data.get("building")
        result = build_data.get("result", None)
        return BuildStatus(building, result)
    except Exception as e:
        print(f"Error fetching build status: {e}")
        return None


def main():
    load_dotenv()  # reads variables from a .env file and sets them in os.environ
    jenkins_url = os.environ["JENKINS_URL"]
    jenkins_token = os.environ["JENKINS_TOKEN"]
    jenkins_user = os.environ["JENKINS_USER"]
    builds = get_builds(jenkins_url, jenkins_user, jenkins_token)
    for build in builds:
        build_data = get_build_status(build["url"], jenkins_user, jenkins_token)
        print(f"Build {build['number']}, Building: {build_data.building}, Result: {build_data.result}")


if __name__ == "__main__":
    main()
