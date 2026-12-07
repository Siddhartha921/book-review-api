
from django.contrib import admin

from .models import Book, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "title",
        "author",
        "isbn",
        "created_by",
        "created_at",
    ]

    search_fields = [
        "title",
        "author",
        "isbn",
    ]

    list_filter = [
        "published_date",
        "created_at",
    ]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "book",
        "user",
        "rating",
        "created_at",
    ]

    list_filter = [
        "rating",
        "created_at",
    ]

    search_fields = [
        "book__title",
        "user__username",
        "comment",
    ]
