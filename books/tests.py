
from datetime import date

from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Book, Review


class BookAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )

        self.client.force_authenticate(user=self.user)

        self.book_data = {
            "title": "Test Book",
            "author": "Test Author",
            "description": "A book for testing.",
            "published_date": "2024-01-01",
            "isbn": "1234567890123",
        }

    def test_create_book(self):
        response = self.client.post(
            "/api/books/",
            self.book_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 1)

    def test_list_books(self):
        Book.objects.create(
            **self.book_data,
            created_by=self.user
        )

        response = self.client.get("/api/books/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthenticated_access(self):
        self.client.force_authenticate(user=None)

        response = self.client.get("/api/books/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class ReviewAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="reviewuser",
            password="testpass123"
        )

        self.client.force_authenticate(user=self.user)

        self.book = Book.objects.create(
            title="Review Test Book",
            author="Test Author",
            description="Testing reviews.",
            published_date=date(2024, 1, 1),
            isbn="9876543210123",
            created_by=self.user
        )

        self.review_data = {
            "book": self.book.id,
            "rating": 5,
            "comment": "Excellent book!"
        }

    def test_create_review(self):
        response = self.client.post(
            "/api/reviews/",
            self.review_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Review.objects.count(), 1)

    def test_invalid_rating(self):
        data = self.review_data.copy()
        data["rating"] = 6

        response = self.client.post(
            "/api/reviews/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_review(self):
        Review.objects.create(
            book=self.book,
            user=self.user,
            rating=5,
            comment="First review"
        )

        response = self.client.post(
            "/api/reviews/",
            self.review_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
