import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
emails = ['admin@gmail.com', 'editor@gmail.com', 'demo@gmail.com']
for e in emails:
    qs = User.objects.filter(email=e)
    if qs.exists():
        for u in qs:
            print(f"Found: id={u.id}, username={u.username}, email={u.email}")
    else:
        print(f"No user with email {e}")
