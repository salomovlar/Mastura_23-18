from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['name']

    def __str__(self):
        return self.name


class Book(models.Model):
    CATEGORY_CHOICES = [
        ('badiiy', 'Badiiy adabiyot'),
        ('ilmiy', 'Ilmiy kitoblar'),
        ('bolalar', 'Bolalar uchun'),
        ('diniy', 'Diniy adabiyotlar'),
    ]

    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=100, verbose_name="Muallif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Kategoriya")
    emoji = models.CharField(max_length=10, default='📖', verbose_name="Emoji")
    stock = models.IntegerField(default=0, verbose_name="Omborda mavjud")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.author}"


class Order(models.Model):
    STATUS_CHOICES = [
        ('yangi', 'Yangi'),
        ('jarayonda', 'Jarayonda'),
        ('yetkazildi', 'Yetkazildi'),
        ('bekor_qilindi', 'Bekor qilindi'),
    ]

    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    address = models.TextField(verbose_name="Manzil")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Kitob")
    quantity = models.IntegerField(default=1, verbose_name="Soni")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Umumiy narx")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='yangi', verbose_name="Holati")
    comment = models.TextField(blank=True, verbose_name="Izoh")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.customer_name} - {self.book.title}"

    def save(self, *args, **kwargs):
        self.total_price = self.book.price * self.quantity
        super().save(*args, **kwargs)
