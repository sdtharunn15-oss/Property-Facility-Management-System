from datetime import date


def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Lease Test Property",
            "property_type": "Apartment",
            "address": "Lease Test Address",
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
            "building_name": "Lease Test Building",
            "building_type": "Residential",
            "total_floors": 10,
            "total_units": 50,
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
            "unit_number": "L-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1200,
            "status": "Vacant",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_tenant(
    manager_client,
    email="lease.tenant@test.com",
):
    response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Lease Tenant",
            "email": email,
            "phone": "9876543210",
            "status": "Active",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]

def create_lease(manager_client):
    property_id = create_property(manager_client)

    building_id = create_building(
        manager_client,
        property_id,
    )

    unit_id = create_unit(
        manager_client,
        building_id,
    )

    tenant_id = create_tenant(
        manager_client,
        f"lease.{property_id}.{building_id}.{unit_id}@test.com",
    )

    response = manager_client.post(
        "/leases",
        json={
            "tenant_id": tenant_id,
            "unit_id": unit_id,
            "start_date": "2026-01-01",
            "end_date": "2026-12-31",
            "monthly_rent": 25000,
            "security_deposit": 50000,
            "status": "Active",
        },
    )

    assert response.status_code == 201

    return response.json()

def test_create_lease_invalid_unit(manager_client):
    tenant_id = create_tenant(
        manager_client,
        "invalid.unit@test.com",
    )

    response = manager_client.post(
        "/leases",
        json={
            "tenant_id": tenant_id,
            "unit_id": 999999,
            "start_date": "2026-01-01",
            "end_date": "2026-12-31",
            "monthly_rent": 25000,
            "security_deposit": 50000,
            "status": "Active",
        },
    )

    assert response.status_code == 404


def test_create_lease_invalid_dates(manager_client):
    property_id = create_property(manager_client)
    building_id = create_building(
        manager_client,
        property_id,
    )
    unit_id = create_unit(
        manager_client,
        building_id,
    )
    tenant_id = create_tenant(
        manager_client,
        "invalid.dates@test.com",
    )

    response = manager_client.post(
        "/leases",
        json={
            "tenant_id": tenant_id,
            "unit_id": unit_id,
            "start_date": "2026-12-31",
            "end_date": "2026-01-01",
            "monthly_rent": 25000,
            "security_deposit": 50000,
            "status": "Active",
        },
    )

    assert response.status_code == 400


def test_get_leases(manager_client):
    create_lease(manager_client)

    response = manager_client.get("/leases")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_lease(manager_client):
    data = create_lease(manager_client)

    lease_id = data["id"]

    response = manager_client.get(
        f"/leases/{lease_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == lease_id


def test_get_nonexistent_lease(manager_client):
    response = manager_client.get(
        "/leases/999999"
    )

    assert response.status_code == 404


def test_get_leases_by_tenant(manager_client):
    data = create_lease(manager_client)

    tenant_id = data["tenant_id"]

    response = manager_client.get(
        f"/leases/tenant/{tenant_id}"
    )

    assert response.status_code == 200

    leases = response.json()

    assert isinstance(leases, list)
    assert len(leases) >= 1
    assert leases[0]["tenant_id"] == tenant_id


def test_get_leases_by_unit(manager_client):
    data = create_lease(manager_client)

    unit_id = data["unit_id"]

    response = manager_client.get(
        f"/leases/unit/{unit_id}"
    )

    assert response.status_code == 200

    leases = response.json()

    assert isinstance(leases, list)
    assert len(leases) >= 1
    assert leases[0]["unit_id"] == unit_id


def test_update_lease(manager_client):
    data = create_lease(manager_client)

    lease_id = data["id"]

    response = manager_client.put(
        f"/leases/{lease_id}",
        json={
            "monthly_rent": 30000,
            "security_deposit": 60000,
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["monthly_rent"] == 30000
    assert updated["security_deposit"] == 60000


def test_update_lease_invalid_dates(manager_client):
    data = create_lease(manager_client)

    lease_id = data["id"]

    response = manager_client.put(
        f"/leases/{lease_id}",
        json={
            "start_date": "2027-01-01",
            "end_date": "2026-01-01",
        },
    )

    assert response.status_code == 400


def test_delete_lease(manager_client):
    data = create_lease(manager_client)

    lease_id = data["id"]

    response = manager_client.delete(
        f"/leases/{lease_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/leases/{lease_id}"
    )

    assert get_response.status_code == 404
