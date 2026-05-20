# 💼 Job Portal

Ek modern job listing aur search platform jo Vue.js aur Django se bana hai. Users yahan jobs dhundh sakte hain aur listings browse kar sakte hain.

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Vue.js 3 |
| Backend | Django (Python) |
| REST API | Django REST Framework |
| Database | SQLite (Dev) / PostgreSQL (Prod) |

---

## ✨ Features

- 🔍 **Job Search** — Title, location aur keywords se jobs search karein
- 📋 **Job Listings** — Saari available jobs ko browse karein
- 📄 **Job Detail Page** — Har job ki poori information dekhein
- 📱 **Responsive Design** — Mobile aur desktop dono pe kaam karta hai

---

## 📁 Project Structure

```
job-portal/
│
├── backend/                  # Django Backend
│   ├── jobs/                 # Jobs app
│   │   ├── models.py         # Job model
│   │   ├── views.py          # API views
│   │   ├── serializers.py    # DRF serializers
│   │   └── urls.py           # URL routes
│   ├── manage.py
│   └── requirements.txt
│
└── frontend/                 # Vue.js Frontend
    ├── src/
│   │   ├── components/       # Reusable components
│   │   ├── views/            # Page views
│   │   ├── router/           # Vue Router
│   │   └── main.js
    ├── public/
    └── package.json
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.9+
- Node.js 16+
- pip & npm

---

### 🔧 Backend Setup (Django)

```bash
# Repository clone karein
git clone https://github.com/your-username/job-portal.git
cd job-portal/backend

# Virtual environment banayein
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Dependencies install karein
pip install -r requirements.txt

# Database migrations run karein
python manage.py migrate

# Development server start karein
python manage.py runserver
```

Backend `http://localhost:8000` pe run karega.

---

### 🎨 Frontend Setup (Vue.js)

```bash
cd job-portal/frontend

# Dependencies install karein
npm install

# Development server start karein
npm run dev
```

Frontend `http://localhost:5173` pe run karega.

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/jobs/` | Saari jobs ki list |
| GET | `/api/jobs/:id/` | Ek specific job ki detail |
| GET | `/api/jobs/?search=keyword` | Jobs search karein |

---

## 📸 Screenshots

> *(Apne project ke screenshots yahan add karein)*

---

## 🛠️ Environment Variables

Backend ke liye `.env` file banayein:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

---

## 🤝 Contributing

1. Repository fork karein
2. Feature branch banayein (`git checkout -b feature/naya-feature`)
3. Changes commit karein (`git commit -m 'Naya feature add kiya'`)
4. Branch push karein (`git push origin feature/naya-feature`)
5. Pull Request open karein

---

## 📄 License

Yeh project [MIT License](LICENSE) ke under hai.

---

## 👨‍💻 Author

**satyam kumar ray**  
GitHub: [@your-username](https://github.com/your-username)

---

> 💡 *Yeh ek personal portfolio project hai — seekhne aur practice karne ke liye banaya gaya hai.*
