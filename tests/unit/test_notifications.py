def create_notification(manager_client):
    response = manager_client.post(
        "/notifications",
        json={
            "user_id": 1,
            "title": "Test Notification",
            "message": "This is a test notification",
            "notification_type": "General",
            "is_read": False,
            "created_at": "2026-08-25T10:00:00",
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_notification(manager_client):
    data = create_notification(manager_client)

    assert data["title"] == "Test Notification"
    assert data["message"] == "This is a test notification"
    assert data["is_read"] is False


def test_create_notification_invalid_user(manager_client):
    response = manager_client.post(
        "/notifications",
        json={
            "user_id": 999999,
            "title": "Invalid User",
            "message": "Test",
            "notification_type": "General",
            "is_read": False,
            "created_at": "2026-08-25T10:00:00",
        },
    )

    assert response.status_code == 404


def test_get_notifications(manager_client):
    create_notification(manager_client)

    response = manager_client.get("/notifications")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_notification(manager_client):
    data = create_notification(manager_client)

    notification_id = data["id"]

    response = manager_client.get(
        f"/notifications/{notification_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == notification_id


def test_get_nonexistent_notification(manager_client):
    response = manager_client.get(
        "/notifications/999999"
    )

    assert response.status_code == 404


def test_get_notifications_by_user(manager_client):
    create_notification(manager_client)

    response = manager_client.get(
        "/notifications/user/1"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_notification(manager_client):
    data = create_notification(manager_client)

    notification_id = data["id"]

    response = manager_client.put(
        f"/notifications/{notification_id}",
        json={
            "title": "Updated Notification",
            "is_read": True,
        },
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["title"] == "Updated Notification"
    assert updated["is_read"] is True


def test_delete_notification(manager_client):
    data = create_notification(manager_client)

    notification_id = data["id"]

    response = manager_client.delete(
        f"/notifications/{notification_id}"
    )

    assert response.status_code in [200, 204]

    get_response = manager_client.get(
        f"/notifications/{notification_id}"
    )

    assert get_response.status_code == 404
