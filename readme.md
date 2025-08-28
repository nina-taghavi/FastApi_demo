# FastAPI Auth Example

This project is a **FastAPI authentication example** using **JWT
tokens** and storing users in a simple JSON file (`users.json`).\
It includes modular structure with **models, routes, services, utils,
and core security**.

------------------------------------------------------------------------

## 📂 Project Structure

    project/
    ├── main.py
    ├── users.json
    ├── app/
    │   ├── models/
    │   │   └── user.py
    │   ├── routes/
    │   │   ├── auth.py
    │   │   └── user.py
    │   ├── services/
    │   │   └── auth_service.py
    │   ├── utils/
    │   │   └── file_manager.py
    │   ├── core/
    │   │   ├── security.py
    │   │   └── deps.py
    │   └── __init__.py
    └── test/
        └── test-api.http

------------------------------------------------------------------------

## 🚀 Setup & Run

1.  **Install dependencies**

    ``` bash
    pip install fastapi uvicorn python-jose passlib[bcrypt]
    ```

2.  **Make sure you have a `users.json` file** in the project root:

    ``` json
    []
    ```

3.  **Run FastAPI**

    ``` bash
    uvicorn main:app --reload
    ```

4.  Open docs: <http://127.0.0.1:8000/docs>

------------------------------------------------------------------------

## 🔑 Authentication Flow

### 1. Register

``` http
POST http://127.0.0.1:8000/auth/register?username=alice&password=secret
```

### 2. Login (get token)

``` http
POST http://127.0.0.1:8000/auth/login
Content-Type: application/x-www-form-urlencoded

username=alice&password=secret
```

Response:

``` json
{
  "access_token": "XXX.YYY.ZZZ",
  "token_type": "bearer"
}
```

### 3. Access protected route

``` http
GET http://127.0.0.1:8000/users/me
Authorization: Bearer XXX
```

------------------------------------------------------------------------

## 🧪 Testing APIs

We added a test file: `test/test-api.http`

### Example:

``` http
### Register
POST http://127.0.0.1:8000/auth/register?username=alice&password=secret

### Login
POST http://127.0.0.1:8000/auth/login
Content-Type: application/x-www-form-urlencoded

username=alice&password=secret

### Get current user (replace XXX with token)
GET http://127.0.0.1:8000/users/me
Authorization: Bearer XXX
```

Open `test/test-api.http` in PyCharm/IntelliJ → click **Run** to execute
requests.

------------------------------------------------------------------------

## 📌 Notes

-   User data is stored in `users.json` (simple demo storage, not for
    production).\
-   Passwords are **hashed with bcrypt** before saving.\
-   Authentication is handled with **JWT tokens**.\
-   You can extend with roles/permissions easily via `app/core/deps.py`.
