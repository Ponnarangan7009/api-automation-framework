import pytest 

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize(
    "firstname, lastname",
    [
        ("Ponnarangan", "Automation"),
        ("John", "Tester"),
        ("David", "Engineer")
    ]
)
def test_create_booking(api_client, booking_data, firstname, lastname):
    payload = booking_data["valid_booking"].copy()
    payload["firstname"] = firstname
    payload["lastname"] = lastname
    response = api_client.post(
    "/booking",
    json=payload
)
    response.raise_for_status()
    status_code = response.status_code

    response_body = response.json()
    booking_id = response_body['bookingid']
    print(booking_id)
    assert 'bookingid' in response_body
    assert isinstance(booking_id, int)

    assert status_code == 200
    assert isinstance(response_body, dict)

    validate_post_response = api_client.get(f'/booking/{booking_id}', timeout = 10)
    data_check = validate_post_response.json()
    assert validate_post_response.status_code == 200
    assert data_check['firstname'] == payload['firstname']
    assert data_check['lastname'] == payload['lastname']
    assert data_check['totalprice'] == payload['totalprice']
    assert data_check['depositpaid'] is payload['depositpaid']

