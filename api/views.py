from django.shortcuts import render

# FOR CONCENTRIC API VIEWS
from rest_framework import generics
from .models import Book
from .serializers import BookSerializer

# Create your apiview views here.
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
        


#######  api view here  #######  
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import BookSerializer
from .models import Book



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
        
    # DELETE - Delete Book
    def delete(self, request, pk):

        try:
            book = Book.objects.get(id=pk)
            book.delete()

            return Response(
                {
                    "message": "Book deleted successfully"
                },
                status=status.HTTP_200_OK
            )

        except Book.DoesNotExist:
            return Response(
                {
                    "message": "Book not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )
        
######## generic api view  ############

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
    
####### concetric apis view ########

### ListAPIView ####
class BookListAPIView(generics.ListAPIView):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    

#### create apis view ####(craete book)
class BookCreateAPIView(generics.CreateAPIView):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
### . RetrieveAPIView – Get a single book###
class BookRetrieveAPIView(generics.RetrieveAPIView):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
##### UpdateAPIView -Update a book ######
class BookUpdateAPIView(generics.UpdateAPIView):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
  
