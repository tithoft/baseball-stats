
from django.urls import path
from . import views

urlpatterns = [
    path('', views.player_search, name='player_search'),
    path(
        'player/<int:player_id>/',
        views.player_detail,
        name='player_detail',
    ),
]
