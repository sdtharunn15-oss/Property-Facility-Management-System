def test_create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Green Valley Apartments",
            "property_type": "Apartment",
            "address": "Chennai Main Road",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 50000,
            "total_units": 100,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["property_name"] == "Green Valley Apartments"
    assert data["property_type"] == "Apartment"
    assert data["city"] == "Chennai"
    assert data["state"] == "Tamil Nadu"
    assert data["total_area"] == 50000
    assert data["total_units"] == 100


def test_get_properties(manager_client):
    response = manager_client.get("/properties")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)


def test_get_property(manager_client):
    create_response = manager_client.post(
        "/properties",
        json={
            "property_name": "Test Villa",
            "property_type": "Villa",
            "address": "Test Street",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 10000,
            "total_units": 5,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    property_id = create_response.json()["id"]

    response = manager_client.get(
        f"/properties/{property_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == property_id
    assert data["property_name"] == "Test Villa"
    assert data["property_type"] == "Villa"


def test_get_nonexistent_property(manager_client):
    response = manager_client.get(
        "/properties/999999"
    )

    assert response.status_code == 404


def test_update_property(manager_client):
    create_response = manager_client.post(
        "/properties",
        json={
            "property_name": "Old Property Name",
            "property_type": "Office",
            "address": "Old Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 20000,
            "total_units": 20,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    property_id = create_response.json()["id"]

    response = manager_client.put(
        f"/properties/{property_id}",
        json={
            "property_name": "Updated Property Name"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == property_id
    assert data["property_name"] == "Updated Property Name"


def test_delete_property(manager_client):
    create_response = manager_client.post(
        "/properties",
        json={
            "property_name": "Delete Property",
            "property_type": "Warehouse",
            "address": "Delete Address",
            "city": "Chennai",
            "state": "Tamil Nadu",
            "total_area": 5000,
            "total_units": 10,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    property_id = create_response.json()["id"]

    response = manager_client.delete(
        f"/properties/{property_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/properties/{property_id}"
    )

    assert get_response.status_code == 404