"""
URL configuration for drf_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from api.views import BookCreateAPIView

##### for concentric view here ##### 
from api.views import BookListAPIView,BookCreateAPIView,BookRetrieveAPIView,BookUpdateAPIView


urlpatterns = [
    path('admin/', admin.site.urls),
    # api view here###
    path('books/create/', BookCreateAPIView.as_view(), name='book-create'),
    path('books/list/', BookCreateAPIView.as_view(), name='book-create'),
    path('books/<int:pk>/', BookCreateAPIView.as_view()),
    
    #### concentric apis view #######
    path('books/', BookListAPIView.as_view()),
    path('books/',BookCreateAPIView.as_view()),
    path('books/<int:pk>/', BookRetrieveAPIView.as_view()),
    path('books/update/<int:pk>/', BookUpdateAPIView.as_view()),
]
