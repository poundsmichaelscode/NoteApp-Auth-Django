from django.urls import path
from . import views

urlpatterns = [
    # Register user
    path('register/', views.CreateUserView.as_view(), name='register'),

    # Notes endpoints
    path('notes/', views.NotelistCreate.as_view(), name='note-list-create'),
    path('notes/delete/<int:pk>/', views.NoteDelete.as_view(), name='note-delete'),
]