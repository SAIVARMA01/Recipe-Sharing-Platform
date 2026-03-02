from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('add/', views.add_recipe, name='add_recipe'),
    path('register/', views.register, name='register'),
    path('like/<int:recipe_id>/', views.toggle_like, name='toggle_like'),
    path('comment/<int:id>/', views.add_comment, name='add_comment'),
    path('edit/<int:id>/', views.edit_recipe, name='edit_recipe'),
    path('delete/<int:id>/', views.delete_recipe, name='delete_recipe'),
    path('rate/<int:recipe_id>/', views.rate_recipe, name='rate_recipe')
]