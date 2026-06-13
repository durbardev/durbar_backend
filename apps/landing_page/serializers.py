from rest_framework import serializers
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


class FounderImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = FounderImage
        fields = ("id", "image", "sort_order")


class HeroSectionSerializer(serializers.ModelSerializer):
    founder_images = FounderImageSerializer(many=True, read_only=True)

    class Meta:
        model = HeroSection
        fields = (
            "id",
            "founder_images",
            "label",
            "title",
            "description",
            "primary_button_text",
            "primary_button_link",
            "secondary_button_text",
            "secondary_button_link",
        )


class TrustedBrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrustedBrand
        fields = ("id", "image", "sort_order", "alt_text")


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ("id", "icon", "title", "description", "sort_order")


class ServicesSectionSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)

    class Meta:
        model = ServicesSection
        fields = ("id", "label", "title", "description", "services")


class ProcessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Process
        fields = ("id", "icon", "title", "description", "sort_order")


class ProcessSectionSerializer(serializers.ModelSerializer):
    processes = ProcessSerializer(many=True, read_only=True)

    class Meta:
        model = ProcessSection
        fields = (
            "id",
            "label",
            "title",
            "description",
            "button_text",
            "button_link",
            "processes",
        )


class PortfolioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Portfolio
        fields = ("id", "image", "title", "category", "year", "url", "sort_order")


class PortfolioSectionSerializer(serializers.ModelSerializer):
    portfolios = PortfolioSerializer(many=True, read_only=True)

    class Meta:
        model = PortfolioSection
        fields = ("id", "label", "title", "description", "portfolios")


class OfferFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfferFeature
        fields = ("id", "title", "sort_order")


class OfferSectionSerializer(serializers.ModelSerializer):
    features = OfferFeatureSerializer(many=True, read_only=True)

    class Meta:
        model = OfferSection
        fields = (
            "id",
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
            "features",
        )


class ClientReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientReview
        fields = (
            "id",
            "rating",
            "review",
            "reviewer_name",
            "reviewer_title",
            "company",
            "avatar",
            "sort_order",
        )


class ClientReviewsSectionSerializer(serializers.ModelSerializer):
    reviews = ClientReviewSerializer(many=True, read_only=True)

    class Meta:
        model = ClientReviewsSection
        fields = (
            "id",
            "label",
            "review_count",
            "title",
            "trust_count",
            "trust_text",
            "button_text",
            "button_link",
            "reviews",
        )


class AppointmentSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentSection
        fields = (
            "id",
            "label",
            "title",
            "description",
            "email",
            "phone",
            "availability",
            "form_label",
            "form_title",
            "button_text",
        )
