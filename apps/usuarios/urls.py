from django.urls import path
from django.contrib.auth import views as auth_views
from .views import cadastro_cliente, area_funcionario

urlpatterns = [
    # cadastro cliente
    path('cadastro/', cadastro_cliente, name='cadastro'),

    # login e logout (views prontas do Django)
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='usuarios/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # área restrita para funcionários
    path('funcionario/', area_funcionario, name='area_funcionario'),
]
