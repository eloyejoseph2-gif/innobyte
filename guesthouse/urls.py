from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('rooms/', views.rooms, name='rooms'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('book/<int:room_id>/', views.whatsapp_redirect, name='book_room'),
    path('book/', views.whatsapp_redirect, name='book'),
]
