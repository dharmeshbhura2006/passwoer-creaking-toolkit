from app import app


def test_home_page_loads():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Password Security Assessment Toolkit" in response.data


def test_dictionary_generation():
    client = app.test_client()
    response = client.post(
        "/dictionary",
        data={"name": "Rahul", "birth_year": "2003", "nickname": "Raju", "favorite_number": "7"},
    )
    assert response.status_code == 200
    assert b"Dictionary generated" in response.data


def test_hash_demo_and_identifier():
    client = app.test_client()
    response = client.post("/hash-demo", data={"password": "Hello@123"})
    assert response.status_code == 200
    assert b"SHA256" in response.data

    response = client.post("/hash-identifier", data={"hash_value": "5f4dcc3b5aa765d61d8327deb882cf99"})
    assert response.status_code == 200
    assert b"MD5" in response.data
