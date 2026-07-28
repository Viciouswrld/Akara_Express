from django.db import models


class BusinessInfo(models.Model):
    """Singleton-style model holding editable business details, shown across the site."""
    name = models.CharField(max_length=100, default="Akara Express")
    tagline = models.CharField(max_length=200, default="Fresh Akara, Made to Order.")
    phone = models.CharField(max_length=20, default="+2348012345678")
    whatsapp_number = models.CharField(
        max_length=20, default="2348012345678",
        help_text="Digits only, international format, e.g. 2348012345678"
    )
    email = models.EmailField(default="hello@akaraexpress.ng")
    address = models.CharField(max_length=255, default="12 Ogunlana Drive, Surulere, Lagos, Nigeria")
    google_maps_embed_url = models.URLField(blank=True, help_text="Paste a Google Maps embed URL")
    opening_hours = models.TextField(
        default="Mon - Sat: 6:00 AM - 8:00 PM\nSunday: 8:00 AM - 6:00 PM"
    )
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    about_text = models.TextField(
        default=(
            "Akara Express started with one goal: to bring you the freshest, "
            "hottest akara in town without the long queue. Every ball of akara "
            "is made from carefully selected beans, hand-blended and fried to "
            "golden perfection in small batches, so what you pick up is always "
            "fresh, never sitting around."
        )
    )

    class Meta:
        verbose_name = "Business Information"
        verbose_name_plural = "Business Information"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer_name} ({self.rating}★)"


class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Message from {self.name}"
from django.db import models
from django.core.exceptions import ValidationError


from django.core.exceptions import ValidationError


class BusinessSettings(models.Model):
    opening_time = models.TimeField(default="07:00")
    closing_time = models.TimeField(default="19:00")
    capacity_per_hour = models.PositiveIntegerField(default=50)
    reminder_minutes = models.PositiveIntegerField(default=45)

    class Meta:
        verbose_name = "Business Settings"
        verbose_name_plural = "Business Settings"

    def clean(self):
        if self.opening_time >= self.closing_time:
            raise ValidationError(
                "Opening time must be earlier than closing time."
            )

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_settings(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return "Akara Express Settings"


WEEKDAY_CHOICES = [
    (0, "Monday"),
    (1, "Tuesday"),
    (2, "Wednesday"),
    (3, "Thursday"),
    (4, "Friday"),
    (5, "Saturday"),
    (6, "Sunday"),
]


class WeeklyClosure(models.Model):
    weekday = models.PositiveSmallIntegerField(
        choices=WEEKDAY_CHOICES,
        unique=True
    )

    class Meta:
        ordering = ["weekday"]
        verbose_name = "Weekly Closure"
        verbose_name_plural = "Weekly Closures"

    def __str__(self):
        return dict(WEEKDAY_CHOICES)[self.weekday]


class ClosedDate(models.Model):
    date = models.DateField(unique=True)
    reason = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["date"]
        verbose_name = "Closed Date"
        verbose_name_plural = "Closed Dates"

    def __str__(self):
        if self.reason:
            return f"{self.date} - {self.reason}"
        return str(self.date)