# API Contract - User Profile
**Endpoint:** `/api/v1/profile`
**Method:** `GET`
**Response Body (JSON):**
{
 "id": 1,
 "username": "mahasiswa_sd",
 "email": "mhs@univ.ac.id",
 "avatar_url": "[https://image.com/avatar.png](https://image.com/avatar.png)"
}

---

# API Contract Login

**Endpoint:** `/api/v1/login`
**Method:** POST

**Request Body (JSON):**
{
  "email": "mhs@univ.ac.id",
  "password": "password123"
}

**Response Body (JSON):**
{
  "status": "success",
  "token": "eyJhbGciOiJIUzI1NiIsInR5...",
  "message": "Login berhasil"
}