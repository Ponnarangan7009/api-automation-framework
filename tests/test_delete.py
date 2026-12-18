import pytest

@pytest.mark.regression
def test_delete_booking(api_client, booking_data):

    booking_payload = booking_data['valid_booking']

    # Create booking
    response = api_client.post(
        f'/booking',
        json=booking_payload,
        timeout=20
    )

    response.raise_for_status()

    response_body = response.json()
    booking_id = response_body['bookingid']
    print(f'booking: {booking_id}')

    assert response.status_code == 200
    assert isinstance(booking_id, int)

        # Generate authentication token
    auth_payload = booking_data['auth_payload']

    auth_response = api_client.post(
        f'/auth',
        json=auth_payload,
        timeout=20
    )

    auth_response.raise_for_status()

    auth_response_body = auth_response.json()

    assert auth_response.status_code == 200
    assert isinstance(auth_response_body, dict)
    assert 'token' in auth_response_body

    token = auth_response_body['token']

    assert isinstance(token, str)
    assert token

    headers = {"Cookie": f"token={token}"}

        # Delete booking
    delete_response = api_client.delete(
        f'/booking/{booking_id}',
        headers=headers,
        timeout=20
    )

    delete_response.raise_for_status()

    assert delete_response.status_code == 201

