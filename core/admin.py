from django.contrib import admin
from .models import BusinessInfo, Testimonial, FAQ, ContactMessage


@admin.register(BusinessInfo)
class BusinessInfoAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "address")

    def has_add_permission(self, request):
        return not BusinessInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "rating", "is_published", "created_at")
    list_filter = ("is_published", "rating")
    search_fields = ("customer_name", "comment")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_published")
    list_editable = ("order", "is_published")
    search_fields = ("question", "answer")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "created_at", "is_read")
    list_filter = ("is_read",)
    search_fields = ("name", "email", "message")
    list_editable = ("is_read",)
