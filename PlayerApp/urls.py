from django.urls import path
from .views import *
urlpatterns = [
    path('insert/', InsertPlayerView.as_view(),name='insert_player'),
    path('players/', AllPlayersView.as_view(),name='all_players'),
    path('player/<int:jersey_no>/', SinglePlayerView.as_view(), name='single_player'),
    path('batsmen/', BatsmenView.as_view(), name='batsmen'),
    path('bowlers/', BowlersView.as_view(), name='bowlers'),
    path('delete/<int:jersey_no>/', DeletePlayerView.as_view(), name='delete_player'),
    path('update/', InsertPlayerView.as_view(), name='update_player'),

]