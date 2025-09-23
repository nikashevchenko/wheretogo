
from django.urls import path

from places import views
urlpatterns = [
    path('', views.get_random_place , name= 'main_page'),
    path('places/', views.places_list, name='places_list'),
    path('places/<int:place_id>/', views.place_detail, name='place_detail'),
    path('add/', views.add_place, name='add_place'),
]
