def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Visitor Property",
            "property_type": "Apartment",
            "address": "Visitor Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_visitor(manager_client, suffix="1"):
    property_id = create_property(manager_client)

    response = manager_client.post(
        "/visitors",
        json={
            "property_id": property_id,
            "visitor_name": f"Visitor {suffix}",
            "phone": "9876543210",
            "purpose": "Meeting",
            "vehicle_number": "TN01AB1234",
            "entry_time": "2026-08-25T10:00:00",
            "status": "Inside",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_visitor(manager_client):
    data = create_visitor(
        manager_client,
        "create",
    )

    assert data["property_id"] > 0
    assert data["visitor_name"] == "Visitor create"
    assert data["phone"] == "9876543210"
    assert data["purpose"] == "Meeting"
    assert data["vehicle_number"] == "TN01AB1234"
    assert data["status"] == "Inside"


def test_create_visitor_invalid_property(
    manager_client,
):
    response = manager_client.post(
        "/visitors",
        json={
            "property_id": 999999,
            "visitor_name": "Invalid Visitor",
            "phone": "9876543210",
            "purpose": "Meeting",
            "entry_time": "2026-08-25T10:00:00",
            "status": "Inside",
        },
    )

    assert response.status_code == 404


def test_create_visitor_invalid_time(
    manager_client,
):
    property_id = create_property(
        manager_client
    )

    response = manager_client.post(
        "/visitors",
        json={
            "property_id": property_id,
            "visitor_name": "Invalid Time Visitor",
            "phone": "9876543210",
            "purpose": "Meeting",
            "entry_time": "2026-08-25T18:00:00",
            "exit_time": "2026-08-25T10:00:00",
            "status": "Inside",
        },
    )

    assert response.status_code == 400


def test_get_visitors(manager_client):
    create_visitor(
        manager_client,
        "get-all",
    )

    response = manager_client.get(
        "/visitors"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_visitor(manager_client):
    data = create_visitor(
        manager_client,
        "get-one",
    )

    visitor_id = data["id"]

    response = manager_client.get(
        f"/visitors/{visitor_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == visitor_id


def test_get_nonexistent_visitor(manager_client):
    response = manager_client.get(
        "/visitors/999999"
    )

    assert response.status_code == 404


def test_get_visitors_by_property(
    manager_client,
):
    data = create_visitor(
        manager_client,
        "by-property",
    )

    property_id = data["property_id"]

    response = manager_client.get(
        f"/visitors/property/{property_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_visitor(manager_client):
    data = create_visitor(
        manager_client,
        "update",
    )

    visitor_id = data["id"]

    response = manager_client.put(
        f"/visitors/{visitor_id}",
        json={
            "visitor_name": "Updated Visitor",
            "purpose": "Property Inspection",
            "status": "Exited",
            "exit_time": "2026-08-25T12:00:00",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["visitor_name"] == "Updated Visitor"
    assert updated["purpose"] == "Property Inspection"
    assert updated["status"] == "Exited"
    assert updated["exit_time"] is not None


def test_update_visitor_invalid_time(
    manager_client,
):
    data = create_visitor(
        manager_client,
        "invalid-update",
    )

    visitor_id = data["id"]

    response = manager_client.put(
        f"/visitors/{visitor_id}",
        json={
            "exit_time": "2026-08-25T09:00:00",
        },
    )

    assert response.status_code == 400


def test_delete_visitor(manager_client):
    data = create_visitor(
        manager_client,
        "delete",
    )

    visitor_id = data["id"]

    response = manager_client.delete(
        f"/visitors/{visitor_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/visitors/{visitor_id}"
    )

    assert get_response.status_code == 404
