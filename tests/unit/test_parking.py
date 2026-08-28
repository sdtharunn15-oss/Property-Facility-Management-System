def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Parking Test Property",
            "property_type": "Apartment",
            "address": "Parking Address",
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
            "building_name": "Parking Building",
            "building_type": "Residential",
            "total_floors": 5,
            "total_units": 20,
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_unit(manager_client, suffix):
    property_id = create_property(manager_client)

    building_id = create_building(
        manager_client,
        property_id,
    )

    response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": f"P-{suffix}",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1000,
            "status": "Vacant",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_parking(manager_client, suffix="1"):
    unit_id = create_unit(
        manager_client,
        suffix,
    )

    response = manager_client.post(
        "/parking",
        json={
            "unit_id": unit_id,
            "parking_number": f"PK-{suffix}",
            "parking_type": "Car",
            "vehicle_number": f"TN01AB{suffix}",
            "status": "Available",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_parking(manager_client):
    data = create_parking(
        manager_client,
        "create",
    )

    assert data["unit_id"] > 0
    assert data["parking_number"] == "PK-create"
    assert data["parking_type"] == "Car"
    assert data["status"] == "Available"


def test_create_parking_invalid_unit(manager_client):
    response = manager_client.post(
        "/parking",
        json={
            "unit_id": 999999,
            "parking_number": "PK-INVALID",
            "parking_type": "Car",
            "vehicle_number": "TN01XX9999",
            "status": "Available",
        },
    )

    assert response.status_code == 404


def test_create_duplicate_parking(manager_client):
    create_parking(
        manager_client,
        "duplicate",
    )

    unit_id = create_unit(
        manager_client,
        "duplicate-unit",
    )

    response = manager_client.post(
        "/parking",
        json={
            "unit_id": unit_id,
            "parking_number": "PK-duplicate",
            "parking_type": "Car",
            "vehicle_number": "TN02XX1234",
            "status": "Available",
        },
    )

    assert response.status_code == 400


def test_get_parking(manager_client):
    data = create_parking(
        manager_client,
        "get",
    )

    response = manager_client.get(
        f"/parking/{data['id']}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == data["id"]


def test_get_nonexistent_parking(manager_client):
    response = manager_client.get(
        "/parking/999999"
    )

    assert response.status_code == 404


def test_get_all_parking(manager_client):
    create_parking(
        manager_client,
        "all",
    )

    response = manager_client.get(
        "/parking"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_parking_by_unit(manager_client):
    data = create_parking(
        manager_client,
        "by-unit",
    )

    response = manager_client.get(
        f"/parking/unit/{data['unit_id']}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_parking(manager_client):
    data = create_parking(
        manager_client,
        "update",
    )

    response = manager_client.put(
        f"/parking/{data['id']}",
        json={
            "vehicle_number": "TN03AB5678",
            "status": "Occupied",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["vehicle_number"] == "TN03AB5678"
    assert updated["status"] == "Occupied"


def test_update_duplicate_parking(manager_client):
    create_parking(
        manager_client,
        "existing",
    )

    data = create_parking(
        manager_client,
        "second",
    )

    response = manager_client.put(
        f"/parking/{data['id']}",
        json={
            "parking_number": "PK-existing",
        },
    )

    assert response.status_code == 400


def test_delete_parking(manager_client):
    data = create_parking(
        manager_client,
        "delete",
    )

    response = manager_client.delete(
        f"/parking/{data['id']}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/parking/{data['id']}"
    )

    assert get_response.status_code == 404
