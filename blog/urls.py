from django.contrib import admin
from django.urls import path, re_path, include

from .views import IndexView, DetailView, CreateView, UpdateView, DeleteView

app_name = 'blog'

urlpatterns = [
    path('new/', CreateView.as_view(), name='create'),
    path('', IndexView.as_view(), name='index'),
    path('<int:pk>/', DetailView.as_view(), name='detail'),
    path('<int:pk>/update/', UpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', DeleteView.as_view(), name='delete'),
]