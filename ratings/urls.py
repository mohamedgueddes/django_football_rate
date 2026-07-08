from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/',   views.login_view,  name='login'),
    path('signup/',  views.signup_view, name='signup'),
    path('logout/',  views.logout_view, name='logout'),

    # Home (requires login)
    path('home/',    views.home,        name='home'),

    # Teams
    path('teams/',                 views.team_list,   name='team_list'),
    path('teams/add/',             views.team_add,    name='team_add'),
    path('teams/<int:pk>/',        views.team_detail, name='team_detail'),
    path('teams/<int:pk>/edit/',   views.team_edit,   name='team_edit'),
    path('teams/<int:pk>/delete/', views.team_delete, name='team_delete'),

    # Players
    path('players/',                  views.player_list,   name='player_list'),
    path('players/add/',              views.player_add,    name='player_add'),
    path('players/<int:pk>/edit/',    views.player_edit,   name='player_edit'),
    path('players/<int:pk>/delete/',  views.player_delete, name='player_delete'),

    # Matches
    path('matches/',                  views.match_list,   name='match_list'),
    path('matches/add/',              views.match_add,    name='match_add'),
    path('matches/<int:pk>/',         views.match_detail, name='match_detail'),
    path('matches/<int:pk>/edit/',    views.match_edit,   name='match_edit'),
    path('matches/<int:pk>/delete/',  views.match_delete, name='match_delete'),
]
