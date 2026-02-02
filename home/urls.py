from django.urls import path
from . import views

# The path function, implementing the views file 
# view function handles the HTTP request 
# home.index is the name to identify the URL pattern
urlpatterns = [
    path('', views.index, name='home.index'),
    path('about', views.about, name='home.about'),

]
