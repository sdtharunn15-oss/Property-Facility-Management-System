def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Utility Property",
            "property_type": "Apartment",
            "address": "Utility Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_building(manager_client, property_id):
    response = manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Utility Building",
            "building_type": "Residential",
            "total_floors": 5,
            "total_units": 20,
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_unit(manager_client, building_id):
    response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "U-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1000,
            "status": "Occupied",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_utility(manager_client, suffix="1"):
    property_id = create_property(manager_client)

    building_id = create_building(
        manager_client,
        property_id,
    )

    unit_id = create_unit(
        manager_client,
        building_id,
    )

    response = manager_client.post(
        "/utilities",
        json={
            "unit_id": unit_id,
            "utility_type": "Electricity",
            "billing_period": f"August-{suffix}",
            "previous_reading": 100,
            "current_reading": 150,
            "rate_per_unit": 10,
            "due_date": "2026-08-31",
            "status": "Pending",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_utility(manager_client):
    data = create_utility(
        manager_client,
        "create",
    )

    assert data["unit_id"] > 0
    assert data["utility_type"] == "Electricity"
    assert data["previous_reading"] == 100
    assert data["current_reading"] == 150
    assert data["units_consumed"] == 50
    assert data["rate_per_unit"] == 10
    assert data["amount"] == 500
    assert data["status"] == "Pending"


def test_create_utility_invalid_unit(manager_client):
    response = manager_client.post(
        "/utilities",
        json={
            "unit_id": 999999,
            "utility_type": "Electricity",
            "billing_period": "August",
            "previous_reading": 100,
            "current_reading": 150,
            "rate_per_unit": 10,
            "due_date": "2026-08-31",
            "status": "Pending",
        },
    )

    assert response.status_code == 404


def test_create_utility_invalid_reading(manager_client):
    property_id = create_property(
        manager_client
    )

    building_id = create_building(
        manager_client,
        property_id,
    )

    unit_id = create_unit(
        manager_client,
        building_id,
    )

    response = manager_client.post(
        "/utilities",
        json={
            "unit_id": unit_id,
            "utility_type": "Electricity",
            "billing_period": "August",
            "previous_reading": 200,
            "current_reading": 150,
            "rate_per_unit": 10,
            "due_date": "2026-08-31",
            "status": "Pending",
        },
    )

    assert response.status_code == 400


def test_get_utilities(manager_client):
    create_utility(
        manager_client,
        "get-all",
    )

    response = manager_client.get(
        "/utilities"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_utility(manager_client):
    data = create_utility(
        manager_client,
        "get-one",
    )

    utility_id = data["id"]

    response = manager_client.get(
        f"/utilities/{utility_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == utility_id


def test_get_nonexistent_utility(manager_client):
    response = manager_client.get(
        "/utilities/999999"
    )

    assert response.status_code == 404


def test_get_utilities_by_unit(manager_client):
    data = create_utility(
        manager_client,
        "by-unit",
    )

    unit_id = data["unit_id"]

    response = manager_client.get(
        f"/utilities/unit/{unit_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_utility(manager_client):
    data = create_utility(
        manager_client,
        "update",
    )

    utility_id = data["id"]

    response = manager_client.put(
        f"/utilities/{utility_id}",
        json={
            "previous_reading": 150,
            "current_reading": 200,
            "rate_per_unit": 12,
            "status": "Paid",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["previous_reading"] == 150
    assert updated["current_reading"] == 200
    assert updated["units_consumed"] == 50
    assert updated["amount"] == 600
    assert updated["status"] == "Paid"


def test_update_utility_invalid_reading(
    manager_client,
):
    data = create_utility(
        manager_client,
        "invalid-update",
    )

    utility_id = data["id"]

    response = manager_client.put(
        f"/utilities/{utility_id}",
        json={
            "previous_reading": 300,
            "current_reading": 200,
        },
    )

    assert response.status_code == 400


def test_delete_utility(manager_client):
    data = create_utility(
        manager_client,
        "delete",
    )

    utility_id = data["id"]

    response = manager_client.delete(
        f"/utilities/{utility_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/utilities/{utility_id}"
    )

    assert get_response.status_code == 404