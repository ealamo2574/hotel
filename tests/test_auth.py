"""Tests de autenticacion: registro, login, perfil, roles."""


class TestRegister:
    def test_register_success(self, client):
        response = client.post("/auth/register", json={
            "name": "newuser",
            "password": "SecurePass789!",
        })
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Usuario registrado exitosamente"
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["user"]["username"] == "newuser"
        assert data["user"]["role"] == "client"

    def test_register_duplicate_username(self, client, registered_user):
        response = client.post("/auth/register", json={
            "name": "testuser",
            "password": "AnotherPass456!",
        })
        assert response.status_code == 400
        assert "ya esta registrado" in response.json()["detail"]

    def test_register_missing_fields(self, client):
        response = client.post("/auth/register", json={"name": "onlyname"})
        assert response.status_code == 422


class TestLogin:
    def test_login_success(self, client, registered_user):
        response = client.post("/auth/login", json={
            "name": "testuser",
            "password": "TestPass123!",
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["user"]["username"] == "testuser"

    def test_login_wrong_password(self, client, registered_user):
        response = client.post("/auth/login", json={
            "name": "testuser",
            "password": "WrongPassword!",
        })
        assert response.status_code == 401

    def test_login_nonexistent_user(self, client):
        response = client.post("/auth/login", json={
            "name": "noexist",
            "password": "SomePass123!",
        })
        assert response.status_code == 404


class TestMe:
    def test_get_me_authenticated(self, client, auth_headers):
        response = client.get("/auth/me", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "testuser"
        assert data["role"] == "client"

    def test_get_me_unauthenticated(self, client):
        response = client.get("/auth/me")
        assert response.status_code == 403

    def test_get_me_invalid_token(self, client):
        response = client.get(
            "/auth/me",
            headers={"Authorization": "Bearer invalid_token_here"},
        )
        assert response.status_code == 401
