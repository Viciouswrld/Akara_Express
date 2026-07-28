from django import forms
from .models import Booking

INPUT_CLASSES = (
    "w-full px-4 py-3 rounded-xl border border-akara-brown/15 dark:border-akara-cream/20 "
    "bg-white dark:bg-white/5 focus:outline-none focus:ring-2 focus:ring-akara-gold text-sm"
)


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "customer_name", "phone_number", "whatsapp_number",
            "pickup_date", "pickup_time", "special_instructions", "payment_method",
        ]
        widgets = {
            "customer_name": forms.TextInput(attrs={"placeholder": "e.g. Adaeze Okonkwo", "class": INPUT_CLASSES}),
            "phone_number": forms.TextInput(attrs={"placeholder": "080X XXX XXXX", "class": INPUT_CLASSES}),
            "whatsapp_number": forms.TextInput(attrs={"placeholder": "Optional, if different from phone", "class": INPUT_CLASSES}),
            "pickup_date": forms.DateInput(attrs={"type": "date", "class": INPUT_CLASSES}),
            "pickup_time": forms.TimeInput(attrs={"type": "time", "class": INPUT_CLASSES}),
            "special_instructions": forms.Textarea(attrs={"rows": 3, "placeholder": "e.g. Extra spicy, no pepper, well done...", "class": INPUT_CLASSES}),
            "payment_method": forms.RadioSelect,
        }


class TrackBookingForm(forms.Form):
    booking_number = forms.CharField(
        max_length=12, label="Booking Number",
        widget=forms.TextInput(attrs={"placeholder": "e.g. AK-123456", "class": INPUT_CLASSES}),
    )
    phone_number = forms.CharField(
        max_length=20, label="Phone Number",
        widget=forms.TextInput(attrs={"placeholder": "The number used to book", "class": INPUT_CLASSES}),
    )
