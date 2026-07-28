from django import forms
from .models import ContactMessage

INPUT_CLASSES = (
    "w-full px-4 py-3 rounded-xl border border-akara-brown/15 dark:border-akara-cream/20 "
    "bg-white dark:bg-white/5 focus:outline-none focus:ring-2 focus:ring-akara-gold text-sm"
)


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name", "class": INPUT_CLASSES}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com", "class": INPUT_CLASSES}),
            "phone": forms.TextInput(attrs={"placeholder": "080X XXX XXXX", "class": INPUT_CLASSES}),
            "message": forms.Textarea(attrs={"placeholder": "How can we help?", "rows": 4, "class": INPUT_CLASSES}),
        }
