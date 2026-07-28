from django.contrib import admin
from .models import Booking, BookingItem


class BookingItemInline(admin.TabularInline):
    model = BookingItem
    extra = 0
    readonly_fields = ("unit_price",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("booking_number", "customer_name", "phone_number", "pickup_date", "pickup_time", "status", "payment_method", "total_amount", "created_at")
    list_filter = ("status", "payment_method", "pickup_date")
    search_fields = ("booking_number", "customer_name", "phone_number")
    list_editable = ("status",)
    readonly_fields = ("booking_number", "created_at")
    inlines = [BookingItemInline]
    date_hierarchy = "created_at"
