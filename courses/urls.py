from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lesson/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('lesson/<int:pk>/present/', views.present_mode, name='present_mode'),
    path('set-language/', views.set_language, name='set_language'),
]
