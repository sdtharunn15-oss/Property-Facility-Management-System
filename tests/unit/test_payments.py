def create_property(manager_client):
    response = manager_client.post(
        "/properties",
        json={
            "property_name": "Payment Test Property",
            "property_type": "Apartment",
            "address": "Payment Address",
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
            "building_name": "Payment Building",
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
            "unit_number": "P-101",
            "unit_type": "2BHK",
            "floor_number": 1,
            "area": 1000,
            "status": "Vacant",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_tenant(manager_client, suffix):
    response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Payment Tenant",
            "email": f"payment.{suffix}@test.com",
            "phone": "9876543210",
            "status": "Active",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_lease(manager_client, suffix):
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
        suffix,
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


def create_invoice(manager_client, suffix):
    lease_id = create_lease(
        manager_client,
        suffix,
    )

    response = manager_client.post(
        "/rent",
        json={
            "lease_id": lease_id,
            "invoice_number": f"PAY-INV-{suffix}",
            "invoice_date": "2026-01-01",
            "due_date": "2026-01-10",
            "amount": 25000,
            "paid_amount": 0,
            "status": "Pending",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_payment(manager_client, suffix="1"):
    invoice_id = create_invoice(
        manager_client,
        suffix,
    )

    response = manager_client.post(
        "/payments",
        json={
            "rent_invoice_id": invoice_id,
            "payment_date": "2026-01-05",
            "amount": 10000,
            "payment_method": "UPI",
            "transaction_reference": f"TXN-{suffix}",
            "status": "Completed",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_payment(manager_client):
    data = create_payment(
        manager_client,
        "create",
    )

    assert data["rent_invoice_id"] > 0
    assert data["amount"] == 10000
    assert data["payment_method"] == "UPI"
    assert data["status"] == "Completed"


def test_create_payment_invalid_invoice(manager_client):
    response = manager_client.post(
        "/payments",
        json={
            "rent_invoice_id": 999999,
            "payment_date": "2026-01-05",
            "amount": 10000,
            "payment_method": "UPI",
            "transaction_reference": "TXN-INVALID",
            "status": "Completed",
        },
    )

    assert response.status_code == 404


def test_create_payment_exceeds_balance(manager_client):
    invoice_id = create_invoice(
        manager_client,
        "exceeds",
    )

    response = manager_client.post(
        "/payments",
        json={
            "rent_invoice_id": invoice_id,
            "payment_date": "2026-01-05",
            "amount": 30000,
            "payment_method": "UPI",
            "transaction_reference": "TXN-EXCEEDS",
            "status": "Completed",
        },
    )

    assert response.status_code == 400


def test_get_payments(manager_client):
    create_payment(
        manager_client,
        "get-all",
    )

    response = manager_client.get(
        "/payments"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_payment(manager_client):
    data = create_payment(
        manager_client,
        "get-one",
    )

    payment_id = data["id"]

    response = manager_client.get(
        f"/payments/{payment_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == payment_id


def test_get_nonexistent_payment(manager_client):
    response = manager_client.get(
        "/payments/999999"
    )

    assert response.status_code == 404


def test_get_payments_by_invoice(manager_client):
    invoice_id = create_invoice(
        manager_client,
        "by-invoice",
    )

    response = manager_client.post(
        "/payments",
        json={
            "rent_invoice_id": invoice_id,
            "payment_date": "2026-01-05",
            "amount": 5000,
            "payment_method": "Cash",
            "transaction_reference": "TXN-BY-INVOICE",
            "status": "Completed",
        },
    )

    assert response.status_code == 201

    response = manager_client.get(
        f"/payments/invoice/{invoice_id}"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_payment(manager_client):
    data = create_payment(
        manager_client,
        "update",
    )

    payment_id = data["id"]

    response = manager_client.put(
        f"/payments/{payment_id}",
        json={
            "payment_method": "Bank Transfer",
            "status": "Completed",
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["payment_method"] == "Bank Transfer"
    assert updated["status"] == "Completed"


def test_delete_payment(manager_client):
    data = create_payment(
        manager_client,
        "delete",
    )

    payment_id = data["id"]

    response = manager_client.delete(
        f"/payments/{payment_id}"
    )

    assert response.status_code == 204

    get_response = manager_client.get(
        f"/payments/{payment_id}"
    )

    assert get_response.status_code == 404
