"""
для того чтобы тесты не скипались, не забудьте задать яндекс токен:
export YA_TOKEN=""
"""

import os
import pytest
import requests

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"
TOKEN = os.getenv("YA_TOKEN")


def create_folder(token: str, path: str) -> requests.Response:
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": path}
    return requests.put(BASE_URL, headers=headers, params=params)


def get_resource(token: str, path: str) -> requests.Response:
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": path}
    return requests.get(BASE_URL, headers=headers, params=params)


@pytest.mark.skipif(not TOKEN, reason="Set YA_TOKEN env var to run Yandex.Disk integration tests")
@pytest.mark.parametrize("folder_path", ["pytest_hw4_folder", "pytest_hw4_folder/nested"])
def test_create_folder_success(folder_path):
    r = create_folder(TOKEN, folder_path)
    assert r.status_code in (201, 409)

    r2 = get_resource(TOKEN, folder_path)
    assert r2.status_code == 200


@pytest.mark.parametrize("bad_token,expected_status", [("", 401), ("BAD_TOKEN", 401)])
def test_create_folder_unauthorized(bad_token, expected_status):
    r = create_folder(bad_token, "pytest_hw4_folder_should_fail")
    assert r.status_code == expected_status


@pytest.mark.skipif(not TOKEN, reason="Set YA_TOKEN env var to run Yandex.Disk integration tests")
def test_get_resource_not_found():
    r = get_resource(TOKEN, "folder_that_definitely_does_not_exist_123456")
    assert r.status_code == 404