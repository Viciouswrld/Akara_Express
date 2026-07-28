from django.urls import path
from . import views

urlpatterns = [
    path("cart/", views.view_cart, name="view_cart"),
    path("cart/add/<int:item_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/update/<int:item_id>/", views.update_cart_item, name="update_cart_item"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("confirmation/<str:booking_number>/", views.booking_confirmation, name="booking_confirmation"),
    path("track/", views.track_booking, name="track_booking"),
    path("history/", views.order_history, name="order_history"),
]
