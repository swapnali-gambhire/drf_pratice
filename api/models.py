from django.db import models


# 1. Author Model
class Author(models.Model):
    author_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.author_name


# 2. Category Model
class Category(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField()
    created_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.category_name


# 3. Book Model
class Book(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    published_date = models.DateField()
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='books'
    )

    def __str__(self):
        return self.title


# 4. Customer Model
class Customer(models.Model):
    customer_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    books = models.ManyToManyField(Book, related_name='customers')

    def __str__(self):
        return self.customer_name
