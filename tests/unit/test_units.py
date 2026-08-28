def create_property(client):
    response = client.post(
        "/properties",
        json={
            "property_name": "Unit Test Property",
            "property_type": "Apartment",
            "address": "Unit Test Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_building(client, property_id):
    response = client.post(
        "/buildings",
        json={
            "property_id": property_id,
            "building_name": "Unit Test Tower",
            "building_type": "Residential",
            "total_floors": 10,
            "total_units": 50,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def test_create_unit(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "A-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1200,
            "status": "Vacant",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["building_id"] == building_id
    assert data["unit_number"] == "A-101"
    assert data["unit_type"] == "2BHK"
    assert data["floor_number"] == 1
    assert data["area"] == 1200
    assert data["status"] == "Vacant"


def test_create_unit_invalid_building(manager_client):
    response = manager_client.post(
        "/units",
        json={
            "building_id": 999999,
            "unit_number": "A-999",
            "unit_type": "1BHK",
            "floor_number": 1,
            "area": 800,
            "status": "Vacant",
        },
    )

    assert response.status_code == 404


def test_get_units(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "B-101",
            "unit_type": "1BHK",
            "floor_number": 1,
            "area": 800,
            "status": "Vacant",
        },
    )

    response = manager_client.get("/units")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_unit(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    create_response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "C-101",
            "unit_type": "3BHK",
            "floor_number": 1,
            "area": 1500,
            "status": "Occupied",
        },
    )

    assert create_response.status_code == 201

    unit_id = create_response.json()["id"]

    response = manager_client.get(
        f"/units/{unit_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == unit_id


def test_get_nonexistent_unit(manager_client):
    response = manager_client.get(
        "/units/999999"
    )

    assert response.status_code == 404


def test_get_units_by_building(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "D-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1100,
            "status": "Vacant",
        },
    )

    response = manager_client.get(
        f"/units/building/{building_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["building_id"] == building_id


def test_update_unit(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    create_response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "E-101",
            "unit_type": "1BHK",
            "floor_number": 1,
            "area": 700,
            "status": "Vacant",
        },
    )

    assert create_response.status_code == 201

    unit_id = create_response.json()["id"]

    response = manager_client.put(
        f"/units/{unit_id}",
        json={
            "unit_number": "E-102",
            "status": "Occupied",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["unit_number"] == "E-102"
    assert data["status"] == "Occupied"


def test_delete_unit(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )

    create_response = manager_client.post(
        "/units",
        json={
            "building_id": building_id,
            "unit_number": "F-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1000,
            "status": "Vacant",
        },
    )

    assert create_response.status_code == 201

    unit_id = create_response.json()["id"]

    response = manager_client.delete(
        f"/units/{unit_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/units/{unit_id}"
    )

    assert get_response.status_code == 404
