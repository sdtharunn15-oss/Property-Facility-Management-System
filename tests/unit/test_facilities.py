def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Facility Property",
            "property_type": "Apartment",
            "address": "Facility Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_facility(manager_client, suffix="1"):
    property_id = create_property(manager_client)

    response = manager_client.post(
        "/facilities",
        json={
            "property_id": property_id,
            "facility_name": f"Swimming Pool {suffix}",
            "facility_type": "Recreation",
            "description": "Common swimming pool",
            "location": "Ground Floor",
            "status": "Available",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_facility(manager_client):
    data = create_facility(
        manager_client,
        "create",
    )

    assert data["property_id"] > 0
    assert data["facility_name"] == "Swimming Pool create"
    assert data["facility_type"] == "Recreation"
    assert data["status"] == "Available"


def test_create_facility_invalid_property(
    manager_client,
):
    response = manager_client.post(
        "/facilities",
        json={
            "property_id": 999999,
            "facility_name": "Invalid Facility",
            "facility_type": "Recreation",
            "description": "Test",
            "location": "Ground Floor",
            "status": "Available",
        },
    )

    assert response.status_code == 404


def test_get_facilities(manager_client):
    create_facility(
        manager_client,
        "get-all",
    )

    response = manager_client.get(
        "/facilities"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_facility(manager_client):
    data = create_facility(
        manager_client,
        "get-one",
    )

    facility_id = data["id"]

    response = manager_client.get(
        f"/facilities/{facility_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == facility_id


def test_get_nonexistent_facility(
    manager_client,
):
    response = manager_client.get(
        "/facilities/999999"
    )

    assert response.status_code == 404


def test_get_facilities_by_property(
    manager_client,
):
    data = create_facility(
        manager_client,
        "by-property",
    )

    property_id = data["property_id"]

    response = manager_client.get(
        f"/facilities/property/{property_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_facility(manager_client):
    data = create_facility(
        manager_client,
        "update",
    )

    facility_id = data["id"]

    response = manager_client.put(
        f"/facilities/{facility_id}",
        json={
            "facility_name": "Updated Swimming Pool",
            "status": "Under Maintenance",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["facility_name"] == "Updated Swimming Pool"
    assert updated["status"] == "Under Maintenance"


def test_delete_facility(manager_client):
    data = create_facility(
        manager_client,
        "delete",
    )

    facility_id = data["id"]

    response = manager_client.delete(
        f"/facilities/{facility_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/facilities/{facility_id}"
    )

    assert get_response.status_code == 404