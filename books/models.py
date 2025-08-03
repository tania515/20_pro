from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Store(models.Model):
    name = models.CharField(max_length=25)
    town = models.CharField(max_length=50)

    class Meta:
        ordering = ['name']
        verbose_name = 'Магазин'
        verbose_name_plural = 'Магазины'
        db_table = 'db_store'

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField(max_length=25)
    country = models.CharField(max_length=50)

    class Meta:
        ordering = ['name']
        verbose_name = 'Издательство'
        verbose_name_plural = 'Издательства'
        db_table = 'db_publisher'

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=25)
    description = models.TextField()

    class Meta:
        ordering = ['name']
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
        db_table = 'db_genre'

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()

    class Meta:
        ordering = ['name']
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        db_table = 'db_author'

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    genre = models.ManyToManyField(Genre, related_name='genre_books')
    store = models.ManyToManyField(Store, related_name='store_books')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='author_books')
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name='publisher_books',
                                  null=True, blank=True)
    published_date = models.DateField()
    description = models.TextField()

    class Meta:
        ordering = ['author', 'title']
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        db_table = 'db_book'

    def __str__(self):
        return self.title


class Review(models.Model):
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Оценка от 1 до 5",
        default=5)
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, null=False)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')

    def __str__(self):
        return f" rating = {self.rating}, review: {self.review} "

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        db_table = 'db_review'
