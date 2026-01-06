from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('vote/<str:pk>', views.vote, name='vote'),
    path('results/<str:pk>', views.results, name='results'),
]
