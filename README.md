# Facebook Profile Clone (Django)

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
python manage.py makemigrations profiles
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

Optional admin: `python manage.py createsuperuser` then visit /admin/

If you already ran migrations before, just run `python manage.py makemigrations profiles` and `python manage.py migrate` again .
