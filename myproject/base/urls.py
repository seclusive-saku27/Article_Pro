from django.urls import path
from . import views

urlpatterns =[
    path('',views.read_page,name='read'),
    path('home/', views.home, name='home'),
    path('update/<int:pk>',views.update_page,name='update'),
    path('delete/<int:pk>',views.delete_page,name='delete'),
]