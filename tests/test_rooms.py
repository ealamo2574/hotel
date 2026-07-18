"""Tests del endpoint de habitaciones."""


class TestAvailableRooms:
    def test_available_rooms_no_filters(self, client):
        response = client.get(
            "/rooms/available",
            params={"entrada": "2026-09-01", "salida": "2026-09-05"},
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0
        assert all("id_habitacion" in r for r in data)
        assert all("tipo" in r for r in data)
        assert all("capacidad" in r for r in data)
        assert all("numero" in r for r in data)

    def test_available_rooms_with_type_filter(self, client):
        response = client.get(
            "/rooms/available",
            params={"entrada": "2026-09-01", "salida": "2026-09-05", "tipo": "suite"},
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0
        assert all(r["tipo"] == "suite" for r in data)

    def test_available_rooms_with_capacity_filter(self, client):
        response = client.get(
            "/rooms/available",
            params={"entrada": "2026-09-01", "salida": "2026-09-05", "capacidad": 3},
        )
        assert response.status_code == 200
        data = response.json()
        assert all(r["capacidad"] >= 3 for r in data)

    def test_available_rooms_invalid_dates(self, client):
        response = client.get(
            "/rooms/available",
            params={"entrada": "2026-09-10", "salida": "2026-09-05"},
        )
        assert response.status_code == 400

    def test_available_rooms_public_access(self, client):
        """El endpoint debe ser accesible sin autenticacion."""
        response = client.get(
            "/rooms/available",
            params={"entrada": "2026-09-01", "salida": "2026-09-05"},
        )
        assert response.status_code == 200
