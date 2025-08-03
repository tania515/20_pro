from django.contrib import admin
from .models import Author, Book, Genre, Publisher, Store, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publisher')
    search_fields = ('title', 'author__name')


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'bio')
    search_fields = ('name', 'bio')


@admin.register(Genre)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')
    search_fields = ('name', 'country')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'rating', 'review', 'created_at')
    search_fields = ('book', 'rating')


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'town')
    search_fields = ('name', 'town')