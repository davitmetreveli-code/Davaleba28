from django.urls import path
from .views import item_list_create, item_delete

urlpatterns = [
    path('api/items/', item_list_create),
    path('api/items/<int:pk>/', item_delete),
]