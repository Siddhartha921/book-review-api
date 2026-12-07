
from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):

    title = models.CharField(max_length=200)

    author = models.CharField(max_length=150)

    description = models.TextField()

    published_date = models.DateField()

    isbn = models.CharField(
        max_length=13,
        unique=True
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="books"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

class Review(models.Model):

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="book_reviews"
    )

    rating = models.PositiveSmallIntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("book", "user")

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"