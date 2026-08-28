def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Rent Test Property",
            "property_type": "Apartment",
            "address": "Rent Test Address",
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
            "building_name": "Rent Test Building",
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
            "unit_number": "R-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1200,
            "status": "Vacant",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_tenant(manager_client, email):
    response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Rent Tenant",
            "email": email,
            "phone": "9876543210",
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_lease(manager_client, suffix="1"):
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
        f"rent.tenant.{suffix}@test.com",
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
    return response.json()["id"]


def create_invoice(manager_client, suffix="1"):
    lease_id = create_lease(
        manager_client,
        suffix,
    )

    response = manager_client.post(
        "/rent",
        json={
            "lease_id": lease_id,
            "invoice_number": f"INV-{suffix}",
            "invoice_date": "2026-01-01",
            "due_date": "2026-01-10",
            "amount": 25000,
            "paid_amount": 0,
            "status": "Pending",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_invoice(manager_client):
    data = create_invoice(manager_client)

    assert data["lease_id"] > 0
    assert data["invoice_number"] == "INV-1"
    assert data["amount"] == 25000
    assert data["paid_amount"] == 0
    assert data["status"] == "Pending"


def test_create_invoice_invalid_lease(manager_client):
    response = manager_client.post(
        "/rent",
        json={
            "lease_id": 999999,
            "invoice_number": "INV-INVALID",
            "invoice_date": "2026-01-01",
            "due_date": "2026-01-10",
            "amount": 25000,
            "paid_amount": 0,
            "status": "Pending",
        },
    )

    assert response.status_code == 404


def test_create_invoice_invalid_dates(manager_client):
    lease_id = create_lease(
        manager_client,
        "invalid-date",
    )

    response = manager_client.post(
        "/rent",
        json={
            "lease_id": lease_id,
            "invoice_number": "INV-INVALID-DATE",
            "invoice_date": "2026-02-01",
            "due_date": "2026-01-01",
            "amount": 25000,
            "paid_amount": 0,
            "status": "Pending",
        },
    )

    assert response.status_code == 400


def test_create_invoice_paid_amount_exceeds_amount(
    manager_client,
):
    lease_id = create_lease(
        manager_client,
        "paid-exceeds",
    )

    response = manager_client.post(
        "/rent",
        json={
            "lease_id": lease_id,
            "invoice_number": "INV-PAID-EXCEEDS",
            "invoice_date": "2026-01-01",
            "due_date": "2026-01-10",
            "amount": 25000,
            "paid_amount": 30000,
            "status": "Paid",
        },
    )

    assert response.status_code == 400


def test_get_invoices(manager_client):
    create_invoice(manager_client, "get-all")

    response = manager_client.get("/rent")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_invoice(manager_client):
    data = create_invoice(
        manager_client,
        "get-one",
    )

    invoice_id = data["id"]

    response = manager_client.get(
        f"/rent/{invoice_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == invoice_id


def test_get_nonexistent_invoice(manager_client):
    response = manager_client.get(
        "/rent/999999"
    )

    assert response.status_code == 404


def test_get_invoices_by_lease(manager_client):
    lease_id = create_lease(
        manager_client,
        "by-lease",
    )

    response = manager_client.post(
        "/rent",
        json={
            "lease_id": lease_id,
            "invoice_number": "INV-BY-LEASE",
            "invoice_date": "2026-01-01",
            "due_date": "2026-01-10",
            "amount": 25000,
            "paid_amount": 0,
            "status": "Pending",
        },
    )

    assert response.status_code == 201

    response = manager_client.get(
        f"/rent/lease/{lease_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_invoice(manager_client):
    data = create_invoice(
        manager_client,
        "update",
    )

    invoice_id = data["id"]

    response = manager_client.put(
        f"/rent/{invoice_id}",
        json={
            "amount": 30000,
            "paid_amount": 30000,
            "status": "Paid",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["amount"] == 30000
    assert updated["paid_amount"] == 30000
    assert updated["status"] == "Paid"


def test_update_invoice_invalid_payment(
    manager_client,
):
    data = create_invoice(
        manager_client,
        "update-invalid",
    )

    invoice_id = data["id"]

    response = manager_client.put(
        f"/rent/{invoice_id}",
        json={
            "paid_amount": 50000,
        },
    )

    assert response.status_code == 400


def test_delete_invoice(manager_client):
    data = create_invoice(
        manager_client,
        "delete",
    )

    invoice_id = data["id"]

    response = manager_client.delete(
        f"/rent/{invoice_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/rent/{invoice_id}"
    )

    assert get_response.status_code == 404
