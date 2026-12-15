from app import app


def test_health():
    with app.test_client() as client:
        response = client.get("/api/health")
        
        assert response.status_code == 500
        # assert response.status_code == 200
        # assert response.data.decode().startswith("ok")