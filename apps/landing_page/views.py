from rest_framework.views import APIView
from utils.helpers import success
from .models import (
    AppointmentSection,
    ClientReviewsSection,
    HeroSection,
    OfferSection,
    PortfolioSection,
    ProcessSection,
    ServicesSection,
    TrustedBrand,
)
from .serializers import (
    AppointmentSectionSerializer,
    ClientReviewsSectionSerializer,
    HeroSectionSerializer,
    OfferSectionSerializer,
    PortfolioSectionSerializer,
    ProcessSectionSerializer,
    ServicesSectionSerializer,
    TrustedBrandSerializer,
)


class LandingPageView(APIView):
    def get(self, request):
        hero_section = (HeroSection.objects.prefetch_related("founder_images") .filter(is_active=True) .first())
        hero_serializer = HeroSectionSerializer(hero_section)
        trusted_brands = TrustedBrand.objects.all()
        services_section = (ServicesSection.objects.prefetch_related("services") .filter(is_active=True) .first())
        process_section = (ProcessSection.objects.prefetch_related("processes") .filter(is_active=True) .first())
        portfolio_section = (PortfolioSection.objects.prefetch_related("portfolios") .filter(is_active=True) .first())
        offer_section = (OfferSection.objects.prefetch_related("features") .filter(is_active=True) .first())
        client_reviews_section = (ClientReviewsSection.objects.prefetch_related("reviews") .filter(is_active=True) .first())
        appointment_section = AppointmentSection.objects.filter(is_active=True).first()

        data = {
            'hero_section': hero_serializer.data,
            'trusted_brands': TrustedBrandSerializer(trusted_brands, many=True).data,
            'services_section': ServicesSectionSerializer(services_section).data,
            'process_section': ProcessSectionSerializer(process_section).data,
            'portfolio_section': PortfolioSectionSerializer(portfolio_section).data,
            'offer_section': OfferSectionSerializer(offer_section).data,
            'client_reviews_section': ClientReviewsSectionSerializer(client_reviews_section).data,
            'appointment_section': AppointmentSectionSerializer(appointment_section).data,
        }

        return success(
            status_code=200,
            message='Landing page retrieved successfully',
            data=data
        )
