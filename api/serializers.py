
from rest_framework import serializers
from .models import Book, Author, Category


class BookSerializer(serializers.Serializer):

    title = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    published_date = serializers.DateField()

    author = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all()
    )

    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all()
    )

    def create(self, validated_data):
        return Book.objects.create(**validated_data)

