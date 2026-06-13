from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from unfold.admin import ModelAdmin, StackedInline

from .models import (
    AppointmentSection,
    ClientReview,
    ClientReviewsSection,
    FounderImage,
    HeroSection,
    OfferFeature,
    OfferSection,
    Portfolio,
    PortfolioSection,
    Process,
    ProcessSection,
    Service,
    ServicesSection,
    TrustedBrand,
)


class FounderImageInline(StackedInline):
    model = FounderImage
    extra = 1
    fields = ("image", "sort_order")


@admin.register(HeroSection)
class HeroSectionAdmin(ModelAdmin):
    list_display = ("title", "is_active", "created_at")
    search_fields = ("title", "description")
    fields = (
        "label",
        "title",
        "description",
        "primary_button_text",
        "primary_button_link",
        "secondary_button_text",
        "secondary_button_link",
        "is_active",
    )
    inlines = (FounderImageInline,)

    def has_add_permission(self, request):
        return not HeroSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        hero_section = HeroSection.objects.first()

        if hero_section:
            return redirect(
                reverse("admin:page_herosection_change", args=[hero_section.pk])
            )

        return redirect(reverse("admin:page_herosection_add"))


@admin.register(TrustedBrand)
class TrustedBrandAdmin(ModelAdmin):
    list_display = ("alt_text", "image", "sort_order")
    ordering = ("sort_order", "id")
    search_fields = ("alt_text", "image")
    fields = ("image", "sort_order", "alt_text")


class ServiceInline(StackedInline):
    model = Service
    extra = 1
    fields = ("icon", "title", "description", "sort_order")


@admin.register(ServicesSection)
class ServicesSectionAdmin(ModelAdmin):
    list_display = ("title", "is_active", "updated_at")
    search_fields = ("label", "title", "description")
    fields = ("label", "title", "description", "is_active")
    inlines = (ServiceInline,)

    def has_add_permission(self, request):
        return not ServicesSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        services_section = ServicesSection.objects.first()

        if services_section:
            return redirect(
                reverse("admin:page_servicessection_change", args=[services_section.pk])
            )

        return redirect(reverse("admin:page_servicessection_add"))


class ProcessInline(StackedInline):
    model = Process
    extra = 1
    fields = ("icon", "title", "description", "sort_order")


@admin.register(ProcessSection)
class ProcessSectionAdmin(ModelAdmin):
    list_display = ("title", "is_active", "updated_at")
    search_fields = ("label", "title", "description")
    fields = (
        "label",
        "title",
        "description",
        "button_text",
        "button_link",
        "is_active",
    )
    inlines = (ProcessInline,)

    def has_add_permission(self, request):
        return not ProcessSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        process_section = ProcessSection.objects.first()

        if process_section:
            return redirect(
                reverse("admin:page_processsection_change", args=[process_section.pk])
            )

        return redirect(reverse("admin:page_processsection_add"))


class PortfolioInline(StackedInline):
    model = Portfolio
    extra = 1
    fields = ("image", "title", "category", "year", "url", "sort_order")


@admin.register(PortfolioSection)
class PortfolioSectionAdmin(ModelAdmin):
    list_display = ("title", "is_active", "updated_at")
    search_fields = ("label", "title", "description")
    fields = ("label", "title", "description", "is_active")
    inlines = (PortfolioInline,)

    def has_add_permission(self, request):
        return not PortfolioSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        portfolio_section = PortfolioSection.objects.first()

        if portfolio_section:
            return redirect(
                reverse(
                    "admin:page_portfoliosection_change",
                    args=[portfolio_section.pk],
                )
            )

        return redirect(reverse("admin:page_portfoliosection_add"))


class OfferFeatureInline(StackedInline):
    model = OfferFeature
    extra = 1
    fields = ("title", "sort_order")


@admin.register(OfferSection)
class OfferSectionAdmin(ModelAdmin):
    list_display = ("title", "price", "currency", "is_active", "updated_at")
    search_fields = ("label", "title", "offer_title")
    fields = (
        "label",
        "title",
        "offer_title",
        "price",
        "currency",
        "button_text",
        "button_link",
        "image",
        "image_caption",
        "image_badge",
        "is_active",
    )
    inlines = (OfferFeatureInline,)

    def has_add_permission(self, request):
        return not OfferSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        offer_section = OfferSection.objects.first()

        if offer_section:
            return redirect(
                reverse("admin:page_offersection_change", args=[offer_section.pk])
            )

        return redirect(reverse("admin:page_offersection_add"))


class ClientReviewInline(StackedInline):
    model = ClientReview
    extra = 1
    fields = (
        "rating",
        "review",
        "reviewer_name",
        "reviewer_title",
        "company",
        "avatar",
        "sort_order",
    )


@admin.register(ClientReviewsSection)
class ClientReviewsSectionAdmin(ModelAdmin):
    list_display = ("title", "review_count", "is_active", "updated_at")
    search_fields = ("label", "title", "trust_text")
    fields = (
        "label",
        "review_count",
        "title",
        "trust_count",
        "trust_text",
        "button_text",
        "button_link",
        "is_active",
    )
    inlines = (ClientReviewInline,)

    def has_add_permission(self, request):
        return not ClientReviewsSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        reviews_section = ClientReviewsSection.objects.first()

        if reviews_section:
            return redirect(
                reverse(
                    "admin:page_clientreviewssection_change",
                    args=[reviews_section.pk],
                )
            )

        return redirect(reverse("admin:page_clientreviewssection_add"))


@admin.register(AppointmentSection)
class AppointmentSectionAdmin(ModelAdmin):
    list_display = ("title", "email", "phone", "is_active", "updated_at")
    search_fields = ("label", "title", "description", "email", "phone")
    fields = (
        "label",
        "title",
        "description",
        "email",
        "phone",
        "availability",
        "form_label",
        "form_title",
        "button_text",
        "is_active",
    )

    def has_add_permission(self, request):
        return not AppointmentSection.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        appointment_section = AppointmentSection.objects.first()

        if appointment_section:
            return redirect(
                reverse(
                    "admin:page_appointmentsection_change",
                    args=[appointment_section.pk],
                )
            )

        return redirect(reverse("admin:page_appointmentsection_add"))
