
from django.db.models import Avg

from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Book, Review
from .serializers import BookSerializer, ReviewSerializer

from .permissions import (
    IsBookOwnerOrReadOnly,
    IsReviewOwnerOrReadOnly,
)


class BookViewSet(viewsets.ModelViewSet):

    serializer_class = BookSerializer

    permission_classes = [
        IsAuthenticated,
        IsBookOwnerOrReadOnly,
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = [
        "author",
        "published_date",
    ]

    search_fields = [
        "title",
        "author",
        "description",
    ]

    ordering_fields = [
        "title",
        "published_date",
        "created_at",
    ]

    def get_queryset(self):

        return Book.objects.annotate(
            average_rating=Avg("reviews__rating")
        ).select_related(
            "created_by"
        ).prefetch_related(
            "reviews__user"
        )

    def perform_create(self, serializer):

        serializer.save(created_by=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):

    serializer_class = ReviewSerializer

    permission_classes = [
        IsAuthenticated,
        IsReviewOwnerOrReadOnly,
    ]

    filter_backends = [
        DjangoFilterBackend,
        OrderingFilter,
    ]

    filterset_fields = [
        "book",
        "rating",
    ]

    ordering_fields = [
        "rating",
        "created_at",
    ]

    def get_queryset(self):

        return Review.objects.select_related(
            "book",
            "user"
        )

    def perform_create(self, serializer):

        book = serializer.validated_data["book"]
        user = self.request.user

        if Review.objects.filter(
            book=book,
            user=user
        ).exists():

            raise ValidationError(
                "You have already reviewed this book."
            )

        serializer.save(user=user)
