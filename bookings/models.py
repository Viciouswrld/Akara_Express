import random
import string
from django.conf import settings
from django.db import models
from menu.models import MenuItem


def generate_booking_number():
    return "AK-" + "".join(random.choices(string.digits, k=6))


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending Confirmation"),
        ("confirmed", "Confirmed"),
        ("preparing", "Preparing"),
        ("ready", "Ready for Pickup"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]
    PAYMENT_CHOICES = [
        ("cash", "Cash on Pickup"),
        ("transfer", "Bank Transfer"),
        ("card", "Card"),
    ]

    booking_number = models.CharField(max_length=12, unique=True, default=generate_booking_number, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="bookings")
    customer_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    whatsapp_number = models.CharField(max_length=20, blank=True)
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    special_instructions = models.TextField(blank=True)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default="cash")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    estimated_prep_minutes = models.PositiveIntegerField(default=20)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.booking_number} - {self.customer_name}"

    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def status_step(self):
        order = ["pending", "confirmed", "preparing", "ready", "completed"]
        return order.index(self.status) if self.status in order else 0


class BookingItem(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="items")
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"

    @property
    def subtotal(self):
        return self.unit_price * self.quantity
