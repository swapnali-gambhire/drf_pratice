from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import BookSerializer


class BookCreateAPIView(APIView):

    def post(self, request):

        serializer = BookSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Book created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        


#####  api view here  #####    
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Book
from .serializers import BookSerializer


class BookCreateAPIView(APIView):

    # POST - Create Book
    def post(self, request):

        serializer = BookSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Book created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # GET - Get All Books
    def get(self, request):
        books=Book.objects.all()
        
        serializer=BookSerializer(books, many=True)
        
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
        
######## generic api view############

from rest_framework import generics, mixins
from .models import Book
from .serializers import BookSerializer


class BookListRetrieveAPIView(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    generics.GenericAPIView
):

    queryset = Book.objects.all()
    serializer_class = BookSerializer

    # GET - List all books
    def get(self, request, *args, **kwargs):

        if 'pk' in kwargs:
            return self.retrieve(request, *args, **kwargs)

        return self.list(request, *args, **kwargs)
  
