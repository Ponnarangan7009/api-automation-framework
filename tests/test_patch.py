import pytest

@pytest.mark.regression
def test_patch_booking(api_client, booking_data):
    # creating a booking 
    booking_payload = booking_data["valid_booking"]
    booking_response = api_client.post(
    f'/booking',
    json=booking_payload,
    timeout=10
)
    booking_response.raise_for_status()
    booking_body = booking_response.json()
    booking_id = booking_body['bookingid']
    status_code = booking_response.status_code
    booking_response_body = booking_response.json()

    assert status_code == 200
    assert isinstance(booking_response_body, dict)
    assert 'bookingid' in booking_response_body
    assert isinstance(booking_response_body['bookingid'], int)

    # create a auth for tokens
    auth_payload = booking_data['auth_payload']

    auth_response = api_client.post(
        f'/auth',
        json=auth_payload,
        timeout=10
)
    auth_response.raise_for_status()

    auth_response_body = auth_response.json()
    token = auth_response_body['token']

    assert auth_response.status_code == 200
    assert isinstance(auth_response_body, dict)
    assert 'token' in auth_response_body
    assert isinstance(token, str)
    assert token
    # preparing the patch request 
    headers = {
    "Cookie": f"token={token}"
}
    patch_payload = {
    "lastname": "Updated"
}
    # actual patch request.
    patch_response = api_client.patch(
    f'/booking/{booking_id}',
    json=patch_payload,
    headers=headers,
    timeout=10
)
    patch_response.raise_for_status()

    assert patch_response.status_code == 200
    get_response = api_client.get(
    f'/booking/{booking_id}',
    timeout=10
)
    get_response.raise_for_status()
    # verify affected fields
    get_response_body = get_response.json()
    assert get_response_body['lastname'] == patch_payload['lastname']

    # Verify unchanged fields
    assert get_response_body['firstname'] == booking_payload['firstname']
    assert get_response_body['totalprice'] == booking_payload['totalprice']
    assert get_response_body['depositpaid'] is booking_payload['depositpaid']

