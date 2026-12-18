
from config.config import BASE_URL, TIME_OUT
from clients.api_client import APIClient
from pathlib import Path
import pytest
import json


@pytest.fixture(scope="session")
def booking_data():
    file_path = Path(__file__).parent.parent / "test_data" / "booking_data.json"
    with open(file_path, "r") as file:
        data = json.load(file)
    return data


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

 
@pytest.fixture(scope="session")
def timeout():
    return TIME_OUT


@pytest.fixture(scope="session")
def api_client(base_url, timeout):
    client = APIClient(base_url, timeout = timeout)
    yield client
    client.session.close()