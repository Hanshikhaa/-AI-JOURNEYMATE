from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('places/', views.places_list, name='places_list'),
    path('places/<int:place_id>/', views.place_detail, name='place_detail'),
    path('register/', views.register, name='register'),
    path('ai-recommend/', views.ai_recommend, name='ai_recommend'),  # ✅ Must match view name
]
