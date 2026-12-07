
from rest_framework import serializers

from .models import Book, Review

class ReviewSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Review

        fields = [
            "id",
            "book",
            "user",
            "username",
            "rating",
            "comment",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "user",
            "username",
            "created_at",
            "updated_at",
        ]

    def validate_rating(self, value):

        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5."
            )

        return value

class BookSerializer(serializers.ModelSerializer):

    created_by_username = serializers.CharField(
        source="created_by.username",
        read_only=True
    )

    reviews = ReviewSerializer(
        many=True,
        read_only=True
    )

    average_rating = serializers.FloatField(
        read_only=True
    )

    class Meta:
        model = Book

        fields = [
            "id",
            "title",
            "author",
            "description",
            "published_date",
            "isbn",
            "created_by",
            "created_by_username",
            "reviews",
            "average_rating",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_by",
            "created_by_username",
            "reviews",
            "average_rating",
            "created_at",
            "updated_at",
        ]