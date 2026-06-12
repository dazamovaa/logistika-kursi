from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lesson/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('lesson/<int:pk>/present/', views.present_mode, name='present_mode'),
    path('set-language/', views.set_language, name='set_language'),
    path('slides/<int:file_pk>/', views.slides_view, name='slides_view'),
    path('search/', views.search_view, name='search'),
    path('register/', views.register_view, name='register'),
]
