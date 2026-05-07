from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Book, Order


def index(request):
    total_books = Book.objects.count()
    sold_books = Order.objects.filter(status='yetkazildi').count()
    remaining_books = Book.objects.filter(stock__gt=0).count()

    context = {
        'total_books': total_books,
        'sold_books': sold_books,
        'remaining_books': remaining_books,
    }
    return render(request, 'books/index.html', context)


def catalog(request):
    category = request.GET.get('category', 'barchasi')

    if category == 'barchasi' or not category:
        books = Book.objects.all()
    else:
        books = Book.objects.filter(category=category)

    categories = dict(Book.CATEGORY_CHOICES)

    context = {
        'books': books,
        'current_category': category,
        'categories': categories,
    }
    return render(request, 'books/catalog.html', context)


def order_create(request):
    if request.method == 'POST':
        try:
            book_id = request.POST.get('book')
            book = Book.objects.get(id=book_id)

            order = Order.objects.create(
                customer_name=request.POST.get('customer_name'),
                phone=request.POST.get('phone'),
                address=request.POST.get('address'),
                book=book,
                quantity=int(request.POST.get('quantity', 1)),
                comment=request.POST.get('comment', '')
            )

            messages.success(request, '✨ Buyurtmangiz qabul qilindi! Tez orada siz bilan bog\'lanamiz.')
            return redirect('order_success')

        except Exception as e:
            messages.error(request, f'Xatolik yuz berdi: {str(e)}')

    books = Book.objects.filter(stock__gt=0)
    return render(request, 'books/order.html', {'books': books})


def order_success(request):
    return render(request, 'books/order_success.html')


def about(request):
    return render(request, 'books/about.html')
