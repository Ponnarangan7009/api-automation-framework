from config.config import BASE_URL
import requests
import pytest

@pytest.mark.smoke
@pytest.mark.regression
def test_get_all_bookings(api_client):
    response = api_client.get("/booking")
    response.raise_for_status()
    status_code = response.status_code
    json_body = response.json()
    response_time = response.elapsed.total_seconds()

    print(f'response status code: {status_code}')
    print(f'reponse time: {response_time}')
    print(f'json data: {json_body}')

    assert response.status_code == 200
    assert isinstance(json_body, list)
    assert len(json_body) > 0

@pytest.mark.known_issue
def test_get_booking_by_id(api_client):
    headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
    response = api_client.get("/booking/41962", headers=headers)
    response.raise_for_status()

    status_code = response.status_code
    json_body = response.json()
    response_time = response.elapsed.total_seconds()
    header = response.headers

    print(f'Header: {header}')
    print(f'response status code: {status_code}')
    print(f'reponse time: {response_time}')
    print(f'json data: {json_body}')

    assert "application/json" in response.headers.get("Content-Type", "")
    assert response.status_code == 200
    assert response_time < 1
    assert isinstance(json_body, dict)
    assert json_body
    assert isinstance(json_body['firstname'], str)
    assert isinstance(json_body['lastname'], str)
    assert isinstance(json_body['totalprice'], int)
    assert isinstance(json_body['depositpaid'], bool)


def test_get_booking_by_query_params(api_client):
    params = {
    "firstname": "Jim",
    "lastname": "Brown"
}
    headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
    response = api_client.get("/booking", params=params, headers=headers)
    response.raise_for_status()

    status_code = response.status_code
    json_body = response.json()
    response_time = response.elapsed.total_seconds()
    header = response.headers
    # request header client-server
    print(response.request.headers)
    # responds header server-client
    print(f'Header: {header}')
    print(f'response status code: {status_code}')
    print(f'reponse time: {response_time}')
    print(f'json data: {json_body}')
    
    assert response.request.headers["Accept"] == "application/json"

    assert "application/json" in response.headers.get("Content-Type", "")
    assert response.status_code == 200
    assert response_time < 1
    assert isinstance(json_body, list)
    assert json_body


@pytest.mark.negative
@pytest.mark.parametrize('test_data', ['bookingXYZ', 999999999, 123456789])
def test_get_invalid_booking_id(api_client, test_data):
    response = api_client.get(f"/booking/{test_data}")
    status_code = response.status_code
    response_body = response.text
    print(f'reponse body json: {response_body}')
    assert status_code == 404

@pytest.mark.negative
def test_get_timeout(api_client):
    try:
        response = api_client.get("/booking", timeout=0.001)
    except requests.exceptions.Timeout:
        print("Request timed out")
    else:
        pytest.fail("Expected a timeout, but the request succeeded")
