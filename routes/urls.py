from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # Register
    path('register/', views.register, name='register'),

    # Login (جاهز من Django)
    path('login/', auth_views.LoginView.as_view(), name='login'),

    # Logout
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('book/<int:route_id>/', views.book_route, name='book'),
path('unbook/<int:route_id>/', views.unbook_route, name='unbook'),
]