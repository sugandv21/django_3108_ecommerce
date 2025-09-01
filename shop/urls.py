from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    home, ProductListView, ProductDetailView,
    add_to_cart, cart_view, remove_from_cart, checkout,
    register
)

urlpatterns = [
    path("", home, name="home"),

    path("products/", ProductListView.as_view(), name="product_list"),
    path("product/<int:pk>/", ProductDetailView.as_view(), name="product_detail"),

    path("product/<int:pk>/add/", add_to_cart, name="add_to_cart"),
    path("cart/", cart_view, name="cart"),
    path("cart/remove/<int:pk>/", remove_from_cart, name="remove_from_cart"),
    path("checkout/", checkout, name="checkout"),

    path("accounts/login/", auth_views.LoginView.as_view(template_name="shop/layout/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(template_name="shop/layout/logged_out.html"), name="logout"),
    path("register/", register, name="register"),
]
