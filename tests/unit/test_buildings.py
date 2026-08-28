def create_property(client):
    response = client.post(
        "/properties",
        json={
            "property_name": "Building Test Property",
            "property_type": "Apartment",
            "address": "Building Test Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def test_create_building(manager_client):
    property_id = create_property(manager_client)

    response = manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Tower A",
            "building_type": "Residential",
            "total_floors": 10,
            "total_units": 50,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["building_name"] == "Tower A"
    assert data["building_type"] == "Residential"
    assert data["property_id"] == property_id
    assert data["total_floors"] == 10
    assert data["total_units"] == 50


def test_create_building_invalid_property(manager_client):
    response = manager_client.post(
        "/buildings",
        json={
            "property_id": 999999,
            "building_name": "Invalid Building",
            "building_type": "Residential",
            "total_floors": 5,
            "total_units": 20,
            "status": "Active",
        },
    )

    assert response.status_code == 404


def test_get_buildings(manager_client):
    property_id = create_property(manager_client)

    manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Tower B",
            "building_type": "Commercial",
            "total_floors": 5,
            "total_units": 20,
            "status": "Active",
        },
    )

    response = manager_client.get("/buildings")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_building(manager_client):
    property_id = create_property(manager_client)

    create_response = manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Tower C",
            "building_type": "Residential",
            "total_floors": 8,
            "total_units": 40,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    building_id = create_response.json()["id"]

    response = manager_client.get(
        f"/buildings/{building_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == building_id


def test_get_nonexistent_building(manager_client):
    response = manager_client.get(
        "/buildings/999999"
    )

    assert response.status_code == 404


def test_get_buildings_by_property(manager_client):
    property_id = create_property(manager_client)

    manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Tower D",
            "building_type": "Residential",
            "total_floors": 6,
            "total_units": 30,
            "status": "Active",
        },
    )

    response = manager_client.get(
        f"/buildings/property/{property_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["property_id"] == property_id


def test_update_building(manager_client):
    property_id = create_property(manager_client)

    create_response = manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Old Tower",
            "building_type": "Office",
            "total_floors": 5,
            "total_units": 20,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    building_id = create_response.json()["id"]

    response = manager_client.put(
        f"/buildings/{building_id}",
        json={
            "building_name": "Updated Tower"
        },
    )

    assert response.status_code == 200
    assert response.json()["building_name"] == "Updated Tower"


def test_delete_building(manager_client):
    property_id = create_property(manager_client)

    create_response = manager_client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Delete Tower",
            "building_type": "Warehouse",
            "total_floors": 3,
            "total_units": 10,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    building_id = create_response.json()["id"]

    response = manager_client.delete(
        f"/buildings/{building_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/buildings/{building_id}"
    )

    assert get_response.status_code == 404
