from django.urls import path
from . import views

urlpatterns = [
# New URL pattern for the home page
path('', views.home, name='home'),
path('register/', views.register, name='register'),
path('tweet/', views.tweet_post, name='tweet_post'),
]