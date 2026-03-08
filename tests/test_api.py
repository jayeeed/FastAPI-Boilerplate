from fastapi import status


def test_root(client):
    """Test the root endpoint returns a welcome message."""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert "message" in response.json()


def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "healthy"


def test_register_user(client):
    """Test user registration."""
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "newuser@example.com",
            "username": "newuser",
            "password": "securepassword",
        },
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert data["username"] == "newuser"
    assert "hashed_password" not in data


def test_register_duplicate_email(client):
    """Test that registering with a duplicate email fails."""
    user_data = {
        "email": "dupe@example.com",
        "username": "user1",
        "password": "password123",
    }
    client.post("/api/v1/auth/register", json=user_data)

    user_data["username"] = "user2"
    response = client.post("/api/v1/auth/register", json=user_data)
    assert response.status_code == status.HTTP_409_CONFLICT


def test_login(client):
    """Test login returns a valid JWT token."""
    # Register first
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "login@example.com",
            "username": "loginuser",
            "password": "mypassword",
        },
    )
    # Login
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "login@example.com", "password": "mypassword"},
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    """Test login with wrong password fails."""
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "wrong@example.com",
            "username": "wronguser",
            "password": "correctpassword",
        },
    )
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "wrong@example.com", "password": "wrongpassword"},
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_create_product_authenticated(client, auth_headers):
    """Test creating a product with authentication."""
    response = client.post(
        "/api/v1/products/",
        json={"name": "Widget", "description": "A nice widget", "price": 9.99},
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "Widget"
    assert data["price"] == 9.99


def test_create_product_unauthenticated(client):
    """Test creating a product without authentication fails."""
    response = client.post(
        "/api/v1/products/",
        json={"name": "Widget", "price": 9.99},
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_read_products(client, auth_headers):
    """Test reading products list."""
    # Create a product
    client.post(
        "/api/v1/products/",
        json={"name": "Widget", "price": 9.99},
        headers=auth_headers,
    )
    response = client.get("/api/v1/products/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data) >= 1


def test_read_product_by_id(client, auth_headers):
    """Test reading a single product by ID."""
    # Create
    create_response = client.post(
        "/api/v1/products/",
        json={"name": "Gadget", "price": 19.99},
        headers=auth_headers,
    )
    product_id = create_response.json()["id"]

    response = client.get(f"/api/v1/products/{product_id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Gadget"


def test_update_product(client, auth_headers):
    """Test updating a product."""
    create_response = client.post(
        "/api/v1/products/",
        json={"name": "Old Name", "price": 5.00},
        headers=auth_headers,
    )
    product_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/products/{product_id}",
        json={"name": "New Name"},
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "New Name"


def test_delete_product(client, auth_headers):
    """Test deleting a product."""
    create_response = client.post(
        "/api/v1/products/",
        json={"name": "Delete Me", "price": 1.00},
        headers=auth_headers,
    )
    product_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/products/{product_id}",
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_200_OK

    # Verify it's gone
    response = client.get(f"/api/v1/products/{product_id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_get_current_user(client, auth_headers):
    """Test the /me endpoint returns the current user."""
    response = client.get("/api/v1/users/me", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["email"] == "test@example.com"


def test_product_not_found(client):
    """Test getting a non-existent product returns 404."""
    response = client.get("/api/v1/products/99999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
