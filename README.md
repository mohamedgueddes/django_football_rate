<<<<<<< HEAD
# ⚽ FootRate — Django Football Rating App

## Quick Start

```bash
# 1. Virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# 2. Install Django
pip install -r requirements.txt

# 3. Create the database
python manage.py migrate

# 4. Load sample data + create admin account
python manage.py shell < seed_data.py

# 5. Run
python manage.py runserver
```

Open **http://127.0.0.1:8000**

---

## Accounts

| Role  | Username | Password | Can do |
|-------|----------|----------|--------|
| Admin | `admin`  | `admin123` | Add / edit / delete teams, players, matches. Set Man of the Match. |
| User  | (sign up yourself) | — | Rate players (1–5 stars) and leave a comment per match. |

---

## What the app does

- **Login page** is the first thing you see
- **Sign up** creates a regular user account
- **Admin** (`admin` / `admin123`) manages all data
- **Regular users** can rate each player 1–5 stars and leave a short comment on any match
- **Community average** rating is shown per player
- **Man of the Match** is set by the admin

---

## Project structure (MVT)

```
footrate/
├── manage.py
├── requirements.txt
├── seed_data.py
├── footrate/           Django config (settings, urls, wsgi)
└── ratings/            Main app
    ├── models.py       Team · Player · Match · PlayerRating
    ├── views.py        All views (auth, CRUD, rating)
    ├── urls.py
    ├── forms.py
    ├── admin.py
    ├── migrations/
    ├── static/css/style.css
    └── templates/
        ├── base.html
        ├── login.html / signup.html
        ├── home.html
        ├── team_list/detail
        ├── player_list
        ├── match_list / match_detail
        ├── form.html (shared add/edit)
        └── confirm_delete.html
```
=======
# django_football_rate
>>>>>>> 4cabb99418cf2d920ba01d5a47f70734b2b8838d
