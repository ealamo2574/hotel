"""Tests del sistema de reservas: creacion, cancelacion, check-in/out."""

from datetime import date, timedelta


def _today_str():
    return date.today().isoformat()


def _future_str(days=30):
    return (date.today() + timedelta(days=days)).isoformat()


class TestCreateReserva:
    def test_create_as_guest(self, client):
        tomorrow = _future_str(1)
        later = _future_str(5)
        response = client.post("/reservas/", json={
            "name": "Invitado Test",
            "age": 30,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "doble",
        })
        assert response.status_code == 200
        data = response.json()
        assert "id_reserva" in data
        assert data["status"] == "pending"

    def test_create_as_authenticated(self, client, auth_headers):
        tomorrow = _future_str(1)
        later = _future_str(5)
        response = client.post("/reservas/", json={
            "name": "Usuario Test",
            "age": 28,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "suite",
        }, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "pending"

    def test_create_underage_rejected(self, client):
        tomorrow = _future_str(1)
        later = _future_str(5)
        response = client.post("/reservas/", json={
            "name": "Menor Test",
            "age": 15,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "simple",
        })
        assert response.status_code == 403

    def test_create_invalid_dates(self, client):
        tomorrow = _future_str(1)
        response = client.post("/reservas/", json={
            "name": "Test",
            "age": 30,
            "fecha_inicio": tomorrow,
            "fecha_fin": _future_str(-1),
            "capacidad": 2,
            "tipo": "simple",
        })
        assert response.status_code == 400

    def test_create_over_capacity(self, client):
        tomorrow = _future_str(1)
        later = _future_str(5)
        response = client.post("/reservas/", json={
            "name": "Test",
            "age": 30,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 10,
            "tipo": "simple",
        })
        assert response.status_code == 404


class TestListReservas:
    def test_list_unauthenticated(self, client):
        response = client.get("/reservas/list")
        assert response.status_code == 403

    def test_list_authenticated(self, client, auth_headers, sample_reservation):
        client.post("/reservas/", json=sample_reservation, headers=auth_headers)
        response = client.get("/reservas/list", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0
        assert all(r["status"] == "pending" for r in data)

    def test_list_admin_sees_all(self, client, admin_headers, sample_reservation):
        client.post("/reservas/", json=sample_reservation)
        response = client.get("/reservas/list", headers=admin_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0


class TestCancelReserva:
    def test_cancel_reserva(self, client, auth_headers, sample_reservation):
        create_resp = client.post("/reservas/", json=sample_reservation, headers=auth_headers)
        reserva_id = create_resp.json()["id_reserva"]

        response = client.patch(f"/reservas/{reserva_id}/cancel", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["message"] == "Reserva cancelada correctamente"

    def test_cancel_other_users_reserva(self, client, auth_headers, registered_user):
        otro_user = {"name": "otro", "password": "OtroPass789!"}
        client.post("/auth/register", json=otro_user)
        resp = client.post("/auth/login", json=otro_user)
        otro_token = resp.json()["access_token"]

        tomorrow = _future_str(1)
        later = _future_str(5)
        create_resp = client.post("/reservas/", json={
            "name": "Otro Cliente",
            "age": 25,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "simple",
        }, headers={"Authorization": f"Bearer {otro_token}"})
        otro_reserva_id = create_resp.json()["id_reserva"]

        response = client.patch(
            f"/reservas/{otro_reserva_id}/cancel",
            headers=auth_headers,
        )
        assert response.status_code == 403


class TestCheckIn:
    def test_check_in_same_day(self, client, auth_headers):
        today_str = _today_str()
        later = _future_str(3)
        create_resp = client.post("/reservas/", json={
            "name": "Checkin Test",
            "age": 30,
            "fecha_inicio": today_str,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "doble",
        }, headers=auth_headers)
        assert create_resp.status_code == 200
        reserva_id = create_resp.json()["id_reserva"]

        response = client.patch(f"/reservas/{reserva_id}/check_in", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["message"] == "Check-in exitoso"

    def test_check_in_wrong_day(self, client, auth_headers):
        tomorrow = _future_str(2)
        later = _future_str(6)
        create_resp = client.post("/reservas/", json={
            "name": "WrongDay Test",
            "age": 30,
            "fecha_inicio": tomorrow,
            "fecha_fin": later,
            "capacidad": 2,
            "tipo": "doble",
        }, headers=auth_headers)
        assert create_resp.status_code == 200
        reserva_id = create_resp.json()["id_reserva"]

        response = client.patch(f"/reservas/{reserva_id}/check_in", headers=auth_headers)
        assert response.status_code == 400
