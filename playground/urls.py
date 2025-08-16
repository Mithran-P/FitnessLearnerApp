# playground/urls.py
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views # Import Django's built-in auth views for login/logout if needed

app_name = 'playground'

urlpatterns = [
   path('', views.homepage, name='homepage'),
   path('community/', views.community_forum, name='community_forum'),
   path('post/<int:pk>/', views.post_detail, name='post_detail'),
   path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
   path('register/', views.register_view, name='register'),
   path('logout/', views.logout_view, name='logout'),
   # IMPORTANT: Changed template_name from 'registration/login.html' to 'login.html'
   path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]
