from django.db import models
from django.core.exceptions import ValidationError
from django.db.models.deletion import ProtectedError


class ProtectedSingletonQuerySet(models.QuerySet):
    def delete(self):
        raise ProtectedError(
            "Landing page sections cannot be deleted.",
            protected_objects=list(self),
        )


class ProtectedSingletonSection(models.Model):
    objects = models.Manager.from_queryset(ProtectedSingletonQuerySet)()

    class Meta:
        abstract = True

    def clean(self):
        super().clean()
        if type(self).objects.exclude(pk=self.pk).exists():
            raise ValidationError("Only one section of this type can exist.")

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ProtectedError(
            "Landing page sections cannot be deleted.",
            protected_objects=[self],
        )


# Hero section
class HeroSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    primary_button_text = models.CharField(max_length=100)
    primary_button_link = models.CharField(max_length=500)
    secondary_button_text = models.CharField(max_length=100, blank=True)
    secondary_button_link = models.CharField(max_length=500, blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        if bool(self.secondary_button_text) != bool(self.secondary_button_link):
            raise ValidationError(
                "Secondary button text and link must be provided together."
            )

# Founder image
class FounderImage(models.Model):
    hero_section = models.ForeignKey(HeroSection, on_delete=models.CASCADE, related_name="founder_images",)
    image = models.ImageField(upload_to="hero_images/founders/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")

    def __str__(self):
        return f"{self.hero_section.title} founder image"

# Trusted brand
class TrustedBrand(models.Model):
    image = models.ImageField(upload_to="trusted_brands/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)
    alt_text = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ("sort_order", "id")
        verbose_name = "Trusted Brand"
        verbose_name_plural = "Trusted Brands"

    def __str__(self):
        return self.alt_text or f"Trusted Brand {self.pk or 'new'}"

# Service section
class ServicesSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Services Section"
        verbose_name_plural = "Services Section"

    def __str__(self):
        return self.title

class Service(models.Model):
    services_section = models.ForeignKey(ServicesSection, on_delete=models.CASCADE, related_name="services",)
    icon = models.ImageField(upload_to="services/icons/", blank=True, null=True)
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")

    def __str__(self):
        return self.title

# Process section
class ProcessSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    button_text = models.CharField(max_length=100)
    button_link = models.CharField(max_length=500)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Process Section"
        verbose_name_plural = "Process Section"

    def __str__(self):
        return self.title

class Process(models.Model):
    process_section = models.ForeignKey(ProcessSection, on_delete=models.CASCADE, related_name="processes",)
    icon = models.ImageField(upload_to="process/icons/", blank=True, null=True)
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")
        verbose_name = "Process"
        verbose_name_plural = "Processes"

    def __str__(self):
        return self.title

# Portfolio section
class PortfolioSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Portfolio Section"
        verbose_name_plural = "Portfolio Section"

    def __str__(self):
        return self.title


class Portfolio(models.Model):
    portfolio_section = models.ForeignKey(PortfolioSection, on_delete=models.CASCADE, related_name="portfolios",)
    image = models.ImageField(upload_to="portfolio/", blank=True, null=True)
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField()
    url = models.CharField(max_length=500, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")
        verbose_name = "Portfolio"
        verbose_name_plural = "Portfolios"

    def __str__(self):
        return self.title


# Offer section
class OfferSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=255)
    offer_title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=20, default="BDT")
    button_text = models.CharField(max_length=100)
    button_link = models.CharField(max_length=500, blank=True)
    image = models.ImageField(upload_to="offers/", blank=True, null=True)
    image_caption = models.CharField(max_length=255, blank=True)
    image_badge = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Offer Section"
        verbose_name_plural = "Offer Section"

    def __str__(self):
        return self.title

# Offer feature
class OfferFeature(models.Model):
    offer_section = models.ForeignKey(
        OfferSection,
        on_delete=models.CASCADE,
        related_name="features",
    )
    title = models.CharField(max_length=255)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")
        verbose_name = "Offer Feature"
        verbose_name_plural = "Offer Features"

    def __str__(self):
        return self.title


# Client reviews section
class ClientReviewsSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    review_count = models.CharField(max_length=50)
    title = models.CharField(max_length=255)
    trust_count = models.CharField(max_length=50, blank=True)
    trust_text = models.CharField(max_length=255, blank=True)
    button_text = models.CharField(max_length=100, blank=True)
    button_link = models.CharField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Client Reviews Section"
        verbose_name_plural = "Client Reviews Section"

    def __str__(self):
        return self.title


class ClientReview(models.Model):
    client_reviews_section = models.ForeignKey(
        ClientReviewsSection,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0)
    review = models.TextField()
    reviewer_name = models.CharField(max_length=150)
    reviewer_title = models.CharField(max_length=150, blank=True)
    company = models.CharField(max_length=150, blank=True)
    avatar = models.ImageField(upload_to="client_reviews/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "id")
        verbose_name = "Client Review"
        verbose_name_plural = "Client Reviews"

    def __str__(self):
        return self.reviewer_name


# Appointment section
class AppointmentSection(ProtectedSingletonSection):
    label = models.CharField(max_length=100, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    availability = models.CharField(max_length=255)
    form_label = models.CharField(max_length=100, blank=True)
    form_title = models.CharField(max_length=255)
    button_text = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Appointment Section"
        verbose_name_plural = "Appointment Section"

    def __str__(self):
        return self.title
