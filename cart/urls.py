from django.urls import path

from  . import views

urlpatterns = [
    path('add/<str:product_slug>', views.add_to_cart, name='cart-add'),
    path('', views.cart_detail, name='cart'),
]