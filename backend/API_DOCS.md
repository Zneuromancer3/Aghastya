# Aghastya Backend API Documentation

## Setup

### 1. Install Dependencies
```bash
cd backend
source ../venv/bin/activate  # or use . ../venv/Scripts/activate on Windows
pip install -r requirements.txt
```

### 2. Environment Variables
Create a `.env` file in the `backend/` directory:
```env
MONGODB_PWD=your-mongodb-password
SECRET_KEY=your-secret-key-for-jwt
```

### 3. Run the Server
```bash
python main.py
```

The server will start on `http://localhost:5000`

---

## API Endpoints

### Health Check
**GET** `/health`
- Returns: `{"status": "ok", "message": "Backend is running"}`
- No authentication required

---

### Register (Signup)
**POST** `/signup`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword",
  "username": "optional_username"
}
```

**Response (201 Created):**
```json
{
  "message": "User registered successfully",
  "user": {
    "_id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "username": "optional_username",
    "created_at": "2025-11-12T21:00:00.000Z",
    "updated_at": "2025-11-12T21:00:00.000Z"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**
- `400 Bad Request`: Missing email/password or invalid format
- `409 Conflict`: Email already registered

---

### Login
**POST** `/login`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

**Response (200 OK):**
```json
{
  "message": "Login successful",
  "user": {
    "_id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "username": "optional_username",
    "created_at": "2025-11-12T21:00:00.000Z",
    "updated_at": "2025-11-12T21:00:00.000Z"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**
- `400 Bad Request`: Missing email/password
- `401 Unauthorized`: Invalid email or password

---

### Get Current User
**GET** `/me`

**Headers:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response (200 OK):**
```json
{
  "_id": "507f1f77bcf86cd799439011",
  "email": "user@example.com",
  "username": "optional_username",
  "created_at": "2025-11-12T21:00:00.000Z",
  "updated_at": "2025-11-12T21:00:00.000Z"
}
```

**Error Responses:**
- `401 Unauthorized`: Missing or invalid token
- `404 Not Found`: User not found

---

## Database Schema

### Users Collection

```javascript
{
  "_id": ObjectId,
  "email": String,           // Unique, lowercase
  "username": String,        // Display name
  "password_hash": String,   // bcrypt hash
  "created_at": Date,
  "updated_at": Date
}
```

---

## Authentication

- JWT tokens are included in the response after signup/login
- Use the token in the `Authorization` header as a Bearer token: `Authorization: Bearer <token>`
- Tokens expire after 24 hours
- Passwords are hashed using bcrypt (werkzeug.security)

---

## Testing

### Example with cURL

**Signup:**
```bash
curl -X POST http://localhost:5000/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Password123","username":"TestUser"}'
```

**Login:**
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Password123"}'
```

**Get Current User (replace TOKEN with actual token):**
```bash
curl -X GET http://localhost:5000/me \
  -H "Authorization: Bearer TOKEN"
```

---

## Next Steps

- Add password reset endpoint
- Add user profile update endpoint
- Add logout/token blacklist
- Add email verification
- Add CORS configuration for frontend integration
