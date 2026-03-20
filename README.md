

# 🚀 Fullstack Notes App (React + Django + JWT)

A full-stack web application that allows users to **register, login, and manage notes**, built with:

* ⚛️ React (Frontend)
* 🐍 Django + Django REST Framework (Backend)
* 🔐 JWT Authentication (SimpleJWT)
* 🌐 Axios for API communication

---

# 📸 Preview

![Image](https://images.openai.com/static-rsc-4/6RsCnJSjxzEzTszez00-4UD-iqW9Rpc7SqTN2JRDJVNDo8Q9y9K-K5OQ2SpZfC0bue36P3GNfqFuhN0h6TWWQDV00xGM-XXpxXtqgm-aMQetiM9YoBGzcIevF1ols0jCkoyqhg99UOy1eFyfyectKNFmMyADR3yabv9V7mUrmsH-cEVuCSJLVBLYIcyu7_4-?purpose=fullsize)

![Image](https://images.openai.com/static-rsc-4/v6sejj9mD_IAS7mRiwMXRttSWzvVdhWVLho0WoWitO3cAcQ6pvm9I1TK3drmVxo86laUa8BAT5Xqs7oD5HCThIYJ4wZxxueWSbworGifNyY6qTHO9p6m4Jya72gH9yxw18BFE12B3sRD0g_ahpPxn50tQz6L6GeSyVqW0Ehe4sh5OgJ4JvI1jjUAZCRCzJw_?purpose=fullsize)

![Image](https://images.openai.com/static-rsc-4/5l-JH2BbK__7zU9_jSG9L0CxyJpKhKB2P7BRy509SFxCcSII6oLMh3qmVWSWI0Sf0FjE5DigQGbx5sWtasHKBUo54fqVYZwkv3n9pHCw2EUijWZGCRZTXCytIvfxtH9_kGAanEBcmx4IRb6Zvuoec5uT4Kpxr9oTWDeMHtSQtE0ebAXuY2C3b8PDd6mHMFeR?purpose=fullsize)

![Image](https://images.openai.com/static-rsc-4/HZwazoAMjmk-82KBt4i7-GOEYAIe0x4Kl28jnjRYygwWiEyWvzgq4M_pARNilCvB1qTVmMNTpDBHdcR3DckvMYHQIZyVRnbUaZ06KNVUYYMPe0OvwpdGpxmOkZWTRBtkk1riAALqZ5oz30s1rju81eKKa6y2AvWfZNvdH4tcX3X-FA8qRymeaG7JbRg369f4?purpose=fullsize)

---

# ✨ Features

* 🔐 User Registration & Login (JWT आधारित authentication)
* 🔄 Token Refresh system
* 📝 Create, View, Delete Notes
* ⚡ Fast API communication with Axios
* 🌍 CORS enabled for frontend-backend communication

---

# 🏗️ Project Structure

```
project-root/
│
├── backend/              # Django backend
│   ├── api/
│   ├── backend/
│   └── manage.py
│
├── frontend/             # React frontend
│   ├── src/
│   └── vite.config.js
│
└── README.md
```

---

# ⚙️ Backend Setup (Django)

### 1. Navigate to backend

```bash
cd backend
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt corsheaders python-dotenv
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Start server

```bash
python manage.py runserver
```

👉 Backend runs on:

```
http://localhost:8000
```

---

# 🌐 API Endpoints

| Method | Endpoint                  | Description     |
| ------ | ------------------------- | --------------- |
| POST   | `/api/register/`          | Register user   |
| POST   | `/api/token/`             | Login (get JWT) |
| POST   | `/api/token/refresh/`     | Refresh token   |
| GET    | `/api/notes/`             | Get notes       |
| POST   | `/api/notes/`             | Create note     |
| DELETE | `/api/notes/delete/<id>/` | Delete note     |

---

# ⚛️ Frontend Setup (React + Vite)

### 1. Navigate to frontend

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Create `.env`

```env
VITE_API_URL=http://localhost:8000
```

### 4. Run app

```bash
npm run dev
```

👉 Frontend runs on:

```
http://localhost:5173
```

---

# 🔌 API Configuration (Axios)

```js
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
});
```

---

# 🔐 Authentication Flow

1. User registers → `/api/register/`
2. User logs in → `/api/token/`
3. Access & Refresh tokens stored in `localStorage`
4. Requests include:

```bash
Authorization: Bearer <access_token>
```

---

# 🧠 Key Technologies

* React (Hooks, Router)
* Axios
* Django REST Framework
* JWT (SimpleJWT)
* SQLite (default)

---

# 🐛 Common Issues

### ❌ 404 Not Found

* Ensure correct endpoint:

```
/api/register/ ✅
/api/user/register/ ❌
```

### ❌ CORS Error

* Make sure:

```python
CORS_ALLOW_ALL_ORIGINS = True
```

### ❌ Token Issues

* Check localStorage:

```js
localStorage.getItem("access")
```

---

# 🚀 Future Improvements

* ✅ Email authentication
* ✅ Password reset
* ✅ User profile
* ✅ Deployment (AWS / Choreo / Vercel)
* ✅ Pagination & search for notes

---

# 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

# 📄 License

This project is open-source and available under the MIT License.

---

# 👨‍💻 Author

**Michael Olayenikan**


