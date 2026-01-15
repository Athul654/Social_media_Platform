from django.urls import path
from . import views
urlpatterns = [
    path('home', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('add/adddetails/', views.adddetails, name='adddetails'),
    path('', views.viewpost, name='viewpost'),
    path('update/<int:id>/', views.update, name='update'),
    path('updaterecord/<int:id>/', views.updaterecord, name='updaterecord'),
    path('delete/<int:id>/', views.delete, name='delete'),
]