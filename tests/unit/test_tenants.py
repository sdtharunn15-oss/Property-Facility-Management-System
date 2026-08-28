def test_create_tenant(manager_client):
    response = manager_client.post(
        "/tenants",
        json={
            "full_name": "John Doe",
            "email": "john.doe@test.com",
            "phone": "9876543210",
            "status": "Active",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["full_name"] == "John Doe"
    assert data["email"] == "john.doe@test.com"
    assert data["phone"] == "9876543210"
    assert data["status"] == "Active"


def test_create_duplicate_tenant(manager_client):
    tenant_data = {
        "full_name": "Jane Doe",
        "email": "jane.doe@test.com",
        "phone": "9876543211",
        "status": "Active",
    }

    first_response = manager_client.post(
        "/tenants",
        json=tenant_data,
    )

    assert first_response.status_code == 201

    second_response = manager_client.post(
        "/tenants",
        json=tenant_data,
    )

    assert second_response.status_code == 400


def test_create_tenant_invalid_email(manager_client):
    response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Invalid Email Tenant",
            "email": "invalid-email",
            "phone": "9876543212",
            "status": "Active",
        },
    )

    assert response.status_code == 422


def test_get_tenants(manager_client):
    response = manager_client.get("/tenants")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_tenant(manager_client):
    create_response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Get Tenant",
            "email": "get.tenant@test.com",
            "phone": "9876543213",
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    tenant_id = create_response.json()["id"]

    response = manager_client.get(
        f"/tenants/{tenant_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == tenant_id


def test_get_nonexistent_tenant(manager_client):
    response = manager_client.get(
        "/tenants/999999"
    )

    assert response.status_code == 404


def test_update_tenant(manager_client):
    create_response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Old Tenant Name",
            "email": "old.tenant@test.com",
            "phone": "9876543214",
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    tenant_id = create_response.json()["id"]

    response = manager_client.put(
        f"/tenants/{tenant_id}",
        json={
            "full_name": "Updated Tenant Name",
            "phone": "9876543299",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["full_name"] == "Updated Tenant Name"
    assert data["phone"] == "9876543299"


def test_update_tenant_duplicate_email(manager_client):
    first_response = manager_client.post(
        "/tenants",
        json={
            "full_name": "First Tenant",
            "email": "first.tenant@test.com",
            "phone": "9876543215",
            "status": "Active",
        },
    )

    second_response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Second Tenant",
            "email": "second.tenant@test.com",
            "phone": "9876543216",
            "status": "Active",
        },
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 201

    second_id = second_response.json()["id"]

    response = manager_client.put(
        f"/tenants/{second_id}",
        json={
            "email": "first.tenant@test.com"
        },
    )

    assert response.status_code == 400


def test_delete_tenant(manager_client):
    create_response = manager_client.post(
        "/tenants",
        json={
            "full_name": "Delete Tenant",
            "email": "delete.tenant@test.com",
            "phone": "9876543217",
            "status": "Active",
        },
    )

    assert create_response.status_code == 201

    tenant_id = create_response.json()["id"]

    response = manager_client.delete(
        f"/tenants/{tenant_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/tenants/{tenant_id}"
    )

    assert get_response.status_code == 404
