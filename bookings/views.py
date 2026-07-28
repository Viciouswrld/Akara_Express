import json
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.db import transaction

from menu.models import MenuItem
from .cart import Cart
from .forms import BookingForm, TrackBookingForm
from .models import Booking, BookingItem


@require_POST
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id, is_available=True)
    try:
        quantity = int(request.POST.get("quantity", 1))
    except (TypeError, ValueError):
        quantity = 1
    quantity = max(1, quantity)

    cart = Cart(request)
    cart.add(menu_item, quantity)

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({"success": True, "cart_count": len(cart), "cart_total": str(cart.total_price())})

    messages.success(request, f"Added {quantity} x {menu_item.name} to your booking.")
    return redirect("menu_list")


@require_POST
def update_cart_item(request, item_id):
    cart = Cart(request)
    try:
        quantity = int(request.POST.get("quantity", 1))
    except (TypeError, ValueError):
        quantity = 1
    cart.update(item_id, quantity)
    return redirect("view_cart")


@require_POST
def remove_from_cart(request, item_id):
    cart = Cart(request)
    cart.remove(item_id)
    return redirect("view_cart")


def view_cart(request):
    cart = Cart(request)
    return render(request, "bookings/cart.html", {"cart": list(cart), "cart_total": cart.total_price()})


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.info(request, "Your booking basket is empty. Add some akara first!")
        return redirect("menu_list")

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                booking = form.save(commit=False)
                if request.user.is_authenticated:
                    booking.user = request.user
                booking.save()
                for entry in cart:
                    BookingItem.objects.create(
                        booking=booking,
                        menu_item=entry["menu_item"],
                        quantity=entry["quantity"],
                        unit_price=entry["price"],
                    )
            cart.clear()
            messages.success(request, "Booking submitted! We can't wait to fry your akara.")
            return redirect("booking_confirmation", booking_number=booking.booking_number)
    else:
        form = BookingForm()

    return render(request, "bookings/booking_form.html", {
        "form": form,
        "cart": list(cart),
        "cart_total": cart.total_price(),
    })


def booking_confirmation(request, booking_number):
    booking = get_object_or_404(Booking, booking_number=booking_number)

    # Build a pre-filled WhatsApp confirmation message
    lines = [f"Hi {booking.customer_name}! Your Akara Express booking {booking.booking_number} is confirmed."]
    for item in booking.items.all():
        lines.append(f"- {item.quantity} x {item.menu_item.name}")
    lines.append(f"Total: NGN {booking.total_amount}")
    lines.append(f"Pickup: {booking.pickup_date} at {booking.pickup_time}")
    whatsapp_text = "%0A".join(lines)

    return render(request, "bookings/confirmation.html", {
        "booking": booking,
        "whatsapp_text": whatsapp_text,
    })


def track_booking(request):
    booking = None
    form = TrackBookingForm(request.GET or None)
    if request.GET and form.is_valid():
        try:
            booking = Booking.objects.get(
                booking_number__iexact=form.cleaned_data["booking_number"].strip(),
                phone_number=form.cleaned_data["phone_number"].strip(),
            )
        except Booking.DoesNotExist:
            messages.error(request, "We couldn't find a booking with those details. Please check and try again.")
    return render(request, "bookings/track.html", {"form": form, "booking": booking})


@login_required
def order_history(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, "bookings/order_history.html", {"bookings": bookings})
