form django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('forum/', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('about/', views.about, name='about'),
    path('technologies/', views.technologies, name='technologies'),
    path('calculate/', views.calculate, name='calculate'),
]