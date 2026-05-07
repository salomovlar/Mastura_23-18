import os
import sys

# Django sozlamalarini yuklash
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ilim_markazi.settings')

import django
django.setup()

from books.models import Book

books_data = [
    {'title': 'Alpomish', 'author': 'Xalq dostoni', 'price': 45000, 'category': 'badiiy', 'emoji': '📖', 'stock': 50},
    {'title': "O'tkan kunlar", 'author': 'Abdulla Qodiriy', 'price': 55000, 'category': 'badiiy', 'emoji': '📕', 'stock': 30},
    {'title': 'Mehrobdan chayon', 'author': 'Abdulla Qahhor', 'price': 40000, 'category': 'badiiy', 'emoji': '📗', 'stock': 25},
    {'title': 'Qobusnoma', 'author': 'Keykovus ibn Iskandar', 'price': 60000, 'category': 'badiiy', 'emoji': '📘', 'stock': 20},
    {'title': 'Bolalar ertaklari', 'author': 'Toplam', 'price': 35000, 'category': 'bolalar', 'emoji': '📙', 'stock': 40},
    {'title': 'Matematika qiyinchiliklari', 'author': 'Ilmiy nashr', 'price': 75000, 'category': 'ilmiy', 'emoji': '📓', 'stock': 15},
    {'title': 'Qur\'on tarjimasi', 'author': 'Muhammad Sodiq', 'price': 50000, 'category': 'diniy', 'emoji': '📔', 'stock': 35},
    {'title': 'Ingliz tili lug\'ati', 'author': 'Zo\'lqarnayn Mamayusupov', 'price': 85000, 'category': 'ilmiy', 'emoji': '📒', 'stock': 10},
]

for data in books_data:
    book, created = Book.objects.get_or_create(
        title=data['title'],
        defaults=data
    )
    if created:
        print(f"Kitob qo'shildi: {data['title']}")
    else:
        print(f"Kitob allaqachon mavjud: {data['title']}")

print(f"Jami kitoblar: {Book.objects.count()}")
