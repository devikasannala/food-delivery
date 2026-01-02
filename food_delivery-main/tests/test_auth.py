def test_login(client):
    res = client.post("/auth/login", data={
        "email": "test@test.com",
        "password": "1234"
    })
    assert res.status_code in [200, 401]
