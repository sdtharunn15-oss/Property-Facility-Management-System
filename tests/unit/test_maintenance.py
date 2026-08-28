def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Maintenance Property",
            "property_type": "Apartment",
            "address": "Maintenance Address",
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
            "building_name": "Maintenance Building",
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
            "unit_number": "M-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1000,
            "status": "Occupied",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_maintenance(manager_client, suffix="1"):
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
        "/maintenance",
        json={
            "unit_id": unit_id,
            "title": f"AC Repair {suffix}",
            "description": "Air conditioner is not working",
            "priority": "High",
            "status": "Open",
            "requested_at": "2026-08-25T10:00:00",
        },
    )

    assert response.status_code == 201

    return response.json()


def test_create_maintenance(manager_client):
    data = create_maintenance(
        manager_client,
        "create",
    )

    assert data["unit_id"] > 0
    assert data["title"] == "AC Repair create"
    assert data["priority"] == "High"
    assert data["status"] == "Open"


def test_create_maintenance_invalid_unit(
    manager_client,
):
    response = manager_client.post(
        "/maintenance",
        json={
            "unit_id": 999999,
            "title": "Invalid Unit Request",
            "description": "Test maintenance request",
            "priority": "Medium",
            "status": "Open",
            "requested_at": "2026-08-25T10:00:00",
        },
    )

    assert response.status_code == 404


def test_get_maintenance_requests(manager_client):
    create_maintenance(
        manager_client,
        "get-all",
    )

    response = manager_client.get(
        "/maintenance"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_maintenance(manager_client):
    data = create_maintenance(
        manager_client,
        "get-one",
    )

    maintenance_id = data["id"]

    response = manager_client.get(
        f"/maintenance/{maintenance_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == maintenance_id


def test_get_nonexistent_maintenance(
    manager_client,
):
    response = manager_client.get(
        "/maintenance/999999"
    )

    assert response.status_code == 404


def test_get_maintenance_by_unit(manager_client):
    data = create_maintenance(
        manager_client,
        "by-unit",
    )

    unit_id = data["unit_id"]

    response = manager_client.get(
        f"/maintenance/unit/{unit_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_maintenance(manager_client):
    data = create_maintenance(
        manager_client,
        "update",
    )

    maintenance_id = data["id"]

    response = manager_client.put(
        f"/maintenance/{maintenance_id}",
        json={
            "title": "Updated AC Repair",
            "status": "In Progress",
            "priority": "Medium",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["title"] == "Updated AC Repair"
    assert updated["status"] == "In Progress"
    assert updated["priority"] == "Medium"


def test_update_maintenance_completed(
    manager_client,
):
    data = create_maintenance(
        manager_client,
        "completed",
    )

    maintenance_id = data["id"]

    response = manager_client.put(
        f"/maintenance/{maintenance_id}",
        json={
            "status": "Completed",
            "completed_at": "2026-08-25T18:00:00",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["status"] == "Completed"
    assert updated["completed_at"] is not None


def test_delete_maintenance(manager_client):
    data = create_maintenance(
        manager_client,
        "delete",
    )

    maintenance_id = data["id"]

    response = manager_client.delete(
        f"/maintenance/{maintenance_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/maintenance/{maintenance_id}"
    )

    assert get_response.status_code == 404
