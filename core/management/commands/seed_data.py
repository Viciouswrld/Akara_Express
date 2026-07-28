from django.core.management.base import BaseCommand
from django.utils.text import slugify

from menu.models import Category, MenuItem
from core.models import BusinessInfo, Testimonial, FAQ


class Command(BaseCommand):
    help = "Seed the database with sample Akara Express data (menu, business info, testimonials, FAQs)."

    def handle(self, *args, **options):
        # Business info
        BusinessInfo.load()
        self.stdout.write(self.style.SUCCESS("Business info ready."))

        # Categories
        akara_cat, _ = Category.objects.get_or_create(name="Akara", slug="akara", defaults={"order": 1})
        combo_cat, _ = Category.objects.get_or_create(name="Combos", slug="combos", defaults={"order": 2})
        drinks_cat, _ = Category.objects.get_or_create(name="Drinks", slug="drinks", defaults={"order": 3})

        items = [
            ("Akara (Single Piece)", akara_cat, 150, "One freshly fried, golden-brown akara ball."),
            ("Akara (Pack of 5)", akara_cat, 700, "Five pieces of hot, crispy akara — great for a quick breakfast."),
            ("Akara (Pack of 10)", akara_cat, 1300, "Ten pieces of akara, perfect for sharing or a bigger appetite."),
            ("Family Pack", akara_cat, 3500, "A generous family-size pack of akara for the whole household."),
            ("Bread & Akara Combo", combo_cat, 900, "Soft bread paired with freshly fried akara."),
            ("Pap (Ogi) + Akara", combo_cat, 850, "Warm pap served with a side of crispy akara."),
            ("Soft Drinks", drinks_cat, 300, "Chilled soft drink of your choice."),
        ]

        for name, category, price, desc in items:
            MenuItem.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    "name": name, "category": category, "price": price,
                    "description": desc, "is_available": True,
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(items)} menu items."))

        faqs = [
            ("Can I pre-order?", "Yes! You can book your akara in advance and choose your preferred pickup date and time.", 1),
            ("How long does preparation take?", "Most orders are ready within 15-25 minutes, depending on order size and how far in advance you book.", 2),
            ("Do you deliver?", "Currently we offer pickup only, but delivery is coming soon. Contact us for special delivery arrangements.", 3),
            ("Which payment methods are accepted?", "We accept cash on pickup, bank transfer, and card payments.", 4),
            ("Can I order for events?", "Absolutely! Reach out via WhatsApp or the contact form for bulk and event orders.", 5),
        ]
        for question, answer, order in faqs:
            FAQ.objects.get_or_create(question=question, defaults={"answer": answer, "order": order})
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(faqs)} FAQs."))

        testimonials = [
            ("Chiamaka N.", 5, "Best akara in Surulere! Booking ahead saves me so much time."),
            ("Tunde A.", 5, "Always hot and fresh when I arrive. Highly recommend the family pack."),
            ("Blessing O.", 4, "Great taste and friendly staff. WhatsApp confirmation is a nice touch."),
        ]
        for name, rating, comment in testimonials:
            Testimonial.objects.get_or_create(customer_name=name, defaults={"rating": rating, "comment": comment})
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(testimonials)} testimonials."))

        self.stdout.write(self.style.SUCCESS("✔ Seed data complete."))
