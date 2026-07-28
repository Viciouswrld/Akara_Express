from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.generic import TemplateView

from menu.models import MenuItem
from .models import Testimonial, FAQ
from .forms import ContactForm


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["featured_items"] = MenuItem.objects.filter(is_available=True)[:6]
        ctx["testimonials"] = Testimonial.objects.filter(is_published=True)[:6]
        return ctx


class AboutView(TemplateView):
    template_name = "core/about.html"


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out! We'll get back to you shortly.")
            return redirect("contact")
    else:
        form = ContactForm()
    faqs = FAQ.objects.filter(is_published=True)
    return render(request, "core/contact.html", {"form": form, "faqs": faqs})
