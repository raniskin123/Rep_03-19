# ProfileVault (IDOR)

## Описание
Можно поменять user_id в URL и получить доступ к чужим профилям.

## Запуск
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8042

 python manage.py createsuperuser
```
Откройте http://127.0.0.1:8042/

Порт: 8042
Тема: IDOR
