import pytest

@pytest.mark.regression
def test_update_booking(api_client, booking_data):

    # Create a booking with POST
    booking_payload = booking_data["valid_booking"]
    booking_response = api_client.post(
        f'/booking',
        json=booking_payload,
        timeout=10
    )

    booking_response.raise_for_status()

    booking_body = booking_response.json()

    assert booking_response.status_code == 200
    assert isinstance(booking_body, dict)
    assert 'bookingid' in booking_body

    booking_id = booking_body['bookingid']

    # Authenticate the server with credentials
    auth_payload = booking_data['auth_payload']

    auth_response = api_client.post(
        f'/auth',
        json=auth_payload,
        timeout=10
    )

    auth_response.raise_for_status()

    auth_body = auth_response.json()

    assert auth_response.status_code == 200
    assert isinstance(auth_body, dict)
    assert 'token' in auth_body

    token = auth_body['token']

    assert isinstance(token, str)
    assert token

    # Prepare updated booking data for PUT method
    updated_booking = booking_data["updated_booking"]
    headers = {
        "Cookie": f"token={token}"
    }

    # Update booking using PUT method
    put_response = api_client.put(
        f'/booking/{booking_id}',
        json=updated_booking,
        headers=headers,
        timeout=10
    )

    put_response.raise_for_status()

    assert put_response.status_code == 200

    # Verify updated booking using GET method 
    get_response = api_client.get(
        f'/booking/{booking_id}',
        timeout=10
    )

    get_response.raise_for_status()

    get_body = get_response.json()

    assert get_body['firstname'] == updated_booking['firstname']
    assert get_body['lastname'] == updated_booking['lastname']
    assert get_body['totalprice'] == updated_booking['totalprice']
    assert get_body['depositpaid'] is updated_booking['depositpaid']
    assert get_body['additionalneeds'] == updated_booking['additionalneeds']