from django.urls import path
from . import views

urlpatterns = [
    path('category/', views.index, name='category.index'),
    path('category/create', views.create, name='category.create'),
    path('category/edit/<int:id>', views.edit, name='category.edit'),
]
