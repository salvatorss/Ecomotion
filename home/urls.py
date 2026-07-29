from django.contrib import admin
from django.urls import path,include
from home import views
urlpatterns = [
    path('',views.index,name="index"),
    path('login_view/',views.login_view,name="login"),
    path('logout_view/',views.logout_view,name="logout"),
    path('carbon_footprint_game/',views.carbon_footprint_game,name="carbon_footprint_game"),
    path('eco_shopping_game/', views.eco_shopping_game, name='eco_shopping_game'),
    path('shopping_game_result/', views.shopping_game_result, name='shopping_game_result'),
    path('profile/',views.profile,name="profile"),
    path('reedem/',views.reedem,name="reedem"),
    path('carbon/',views.carbon,name="carbon"),
    path('game/',views.game,name="game"),
    path('airguard/',views.airguard,name="airguard"),
    path('forestguard/',views.forestguard,name="forestguard"),
    path('redirect-to-second/<path:path>', views.redirect_to_second_project, name='redirect_to_second'),
    path('redirect-to-second/', views.redirect_to_second_project, name='redirect_to_second_default'),
]