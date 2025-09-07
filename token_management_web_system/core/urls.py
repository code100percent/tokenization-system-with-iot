from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('register_organisation/', views.register_organisation, name='register_organisation'),
    path('login_organisation/', views.login_organisation, name='login_organisation'),
    path('logout_organisation/', views.logout_organisation, name='logout_organisation'),
    
    path('home/', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    
    path('generate_tokens/', views.generate_tokens, name='generate_tokens'),
    path('token_service_detail/<int:TokenService_pk>/', views.token_service_detail, name='token_service_detail'),


    path('client_token_service_detail/<int:TokenService_pk>/', views.client_token_service_detail, name='client_token_service_detail')

]
