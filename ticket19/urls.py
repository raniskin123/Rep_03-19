from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
        path('', views.index, name='index'),
    path('profile/', views.profile, name='profile'),
    path('profile/<int:uid>/', views.profile, name='profile_by_id'),
]
