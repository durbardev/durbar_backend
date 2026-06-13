from django.core.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse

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


class HeroSectionTests(TestCase):
    def setUp(self):
        self.hero = HeroSection.objects.create(
            label="Welcome",
            title="Build something bold",
            description="Supporting content",
            primary_button_text="Book now",
            primary_button_link="/appointments/",
        )

    def test_only_one_hero_section_can_exist(self):
        with self.assertRaises(ValidationError):
            HeroSection.objects.create(
                title="Another hero",
                primary_button_text="Contact",
                primary_button_link="/contact/",
            )

    def test_updates_modify_the_existing_hero(self):
        self.hero.title = "Updated heading"
        self.hero.save()

        self.assertEqual(HeroSection.objects.count(), 1)
        self.assertEqual(HeroSection.objects.get().title, "Updated heading")

    def test_hero_section_cannot_be_deleted(self):
        with self.assertRaises(ProtectedError):
            self.hero.delete()

        with self.assertRaises(ProtectedError):
            HeroSection.objects.all().delete()

    def test_secondary_button_text_and_link_are_paired(self):
        self.hero.secondary_button_text = "Learn more"

        with self.assertRaises(ValidationError):
            self.hero.save()

    def test_landing_page_returns_single_hero_with_founder_images(self):
        FounderImage.objects.create(
            hero_section=self.hero,
            image="hero_images/founders/founder.jpg",
        )

        response = self.client.get(reverse("landing-page"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["data"]["hero_section"]["title"], self.hero.title)
        self.assertEqual(len(response.json()["data"]["hero_section"]["founder_images"]), 1)


class TrustedBrandTests(TestCase):
    def test_landing_page_allows_trusted_brand_without_image(self):
        TrustedBrand.objects.create(alt_text="Brand without image")

        response = self.client.get(reverse("landing-page"))
        trusted_brand = response.json()["data"]["trusted_brands"][0]

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(trusted_brand["image"])

    def test_landing_page_returns_trusted_brands_in_display_order(self):
        TrustedBrand.objects.create(
            image="trusted_brands/second.png",
            sort_order=2,
            alt_text="Second Brand",
        )
        TrustedBrand.objects.create(
            image="trusted_brands/first.png",
            sort_order=1,
            alt_text="First Brand",
        )

        response = self.client.get(reverse("landing-page"))
        trusted_brands = response.json()["data"]["trusted_brands"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual([brand["sort_order"] for brand in trusted_brands], [1, 2])
        self.assertEqual(trusted_brands[0]["alt_text"], "First Brand")
        self.assertEqual(trusted_brands[0]["image"], "/media/trusted_brands/first.png")

    def test_trusted_brands_with_same_sort_order_use_creation_order(self):
        TrustedBrand.objects.create(
            image="trusted_brands/first.png",
            sort_order=1,
            alt_text="First Brand",
        )
        TrustedBrand.objects.create(
            image="trusted_brands/second.png",
            sort_order=1,
            alt_text="Second Brand",
        )

        self.assertEqual(
            list(TrustedBrand.objects.values_list("alt_text", flat=True)),
            ["First Brand", "Second Brand"],
        )


class ServicesSectionTests(TestCase):
    def setUp(self):
        self.services_section = ServicesSection.objects.create(
            label="What we do",
            title="Digital solutions built to move brands forward.",
            description="Strategy, design, and technology together.",
        )

    def test_only_one_services_section_can_exist(self):
        with self.assertRaises(ValidationError):
            ServicesSection.objects.create(title="Another services section")

    def test_services_section_cannot_be_deleted(self):
        with self.assertRaises(ProtectedError):
            self.services_section.delete()

        with self.assertRaises(ProtectedError):
            ServicesSection.objects.all().delete()

    def test_landing_page_returns_ordered_services(self):
        Service.objects.create(
            services_section=self.services_section,
            icon="services/icons/mobile.png",
            title="Mobile App Development",
            sort_order=2,
        )
        Service.objects.create(
            services_section=self.services_section,
            icon="services/icons/web.png",
            title="Web Development",
            sort_order=1,
        )

        response = self.client.get(reverse("landing-page"))
        services_section = response.json()["data"]["services_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(services_section["label"], "What we do")
        self.assertEqual(
            [service["title"] for service in services_section["services"]],
            ["Web Development", "Mobile App Development"],
        )


class ProcessSectionTests(TestCase):
    def setUp(self):
        self.process_section = ProcessSection.objects.create(
            label="How we work",
            title="A clear process. Better outcomes.",
            description="Every project moves through a focused process.",
            button_text="Start a project",
            button_link="/appointments/",
        )

    def test_only_one_process_section_can_exist(self):
        with self.assertRaises(ValidationError):
            ProcessSection.objects.create(
                title="Another process section",
                button_text="Contact us",
                button_link="/contact/",
            )

    def test_process_section_cannot_be_deleted(self):
        with self.assertRaises(ProtectedError):
            self.process_section.delete()

        with self.assertRaises(ProtectedError):
            ProcessSection.objects.all().delete()

    def test_landing_page_returns_ordered_processes(self):
        Process.objects.create(
            process_section=self.process_section,
            icon="process/icons/build.png",
            title="Design & Build",
            sort_order=2,
        )
        Process.objects.create(
            process_section=self.process_section,
            icon="process/icons/discovery.png",
            title="Discovery & Strategy",
            sort_order=1,
        )

        response = self.client.get(reverse("landing-page"))
        process_section = response.json()["data"]["process_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(process_section["button_text"], "Start a project")
        self.assertEqual(
            [process["title"] for process in process_section["processes"]],
            ["Discovery & Strategy", "Design & Build"],
        )


class PortfolioSectionTests(TestCase):
    def setUp(self):
        self.portfolio_section = PortfolioSection.objects.create(
            label="Selected work",
            title="Ideas made visible.",
            description="A selection of digital products and brand experiences.",
        )

    def test_only_one_portfolio_section_can_exist(self):
        with self.assertRaises(ValidationError):
            PortfolioSection.objects.create(title="Another portfolio section")

    def test_portfolio_section_cannot_be_deleted(self):
        with self.assertRaises(ProtectedError):
            self.portfolio_section.delete()

        with self.assertRaises(ProtectedError):
            PortfolioSection.objects.all().delete()

    def test_landing_page_returns_ordered_portfolios(self):
        Portfolio.objects.create(
            portfolio_section=self.portfolio_section,
            image="portfolio/forma.png",
            title="Forma Studio",
            category="Brand Identity",
            year=2025,
            sort_order=2,
        )
        Portfolio.objects.create(
            portfolio_section=self.portfolio_section,
            image="portfolio/nexa.png",
            title="Nexa Finance",
            category="Web Application",
            year=2026,
            url="#",
            sort_order=1,
        )

        response = self.client.get(reverse("landing-page"))
        portfolio_section = response.json()["data"]["portfolio_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(portfolio_section["label"], "Selected work")
        self.assertEqual(
            [portfolio["title"] for portfolio in portfolio_section["portfolios"]],
            ["Nexa Finance", "Forma Studio"],
        )
        self.assertEqual(portfolio_section["portfolios"][0]["year"], 2026)
        self.assertEqual(
            portfolio_section["portfolios"][0]["url"],
            "#",
        )


class OfferSectionTests(TestCase):
    def test_landing_page_returns_offer_with_ordered_features(self):
        offer_section = OfferSection.objects.create(
            label="Limited-time offer",
            title="Everything you need to start selling online.",
            offer_title="Complete ecommerce solution",
            price="18000.00",
            currency="BDT",
            button_text="Claim this offer",
            button_link="#",
            image_caption="Designed, developed, and ready to launch.",
            image_badge="Launch ready",
        )
        OfferFeature.objects.create(
            offer_section=offer_section,
            title="Payment gateway integration",
            sort_order=2,
        )
        OfferFeature.objects.create(
            offer_section=offer_section,
            title="Responsive ecommerce website",
            sort_order=1,
        )

        response = self.client.get(reverse("landing-page"))
        offer = response.json()["data"]["offer_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(offer["price"], "18000.00")
        self.assertEqual(offer["button_link"], "#")
        self.assertIsNone(offer["image"])
        self.assertEqual(
            [feature["title"] for feature in offer["features"]],
            ["Responsive ecommerce website", "Payment gateway integration"],
        )


class ClientReviewsSectionTests(TestCase):
    def test_landing_page_returns_ordered_client_reviews(self):
        reviews_section = ClientReviewsSection.objects.create(
            label="Client reviews",
            review_count="550+",
            title="Reviews from industry leaders",
            trust_count="10,000+",
            trust_text="people already trust our services.",
            button_text="Start a project",
            button_link="#",
        )
        ClientReview.objects.create(
            client_reviews_section=reviews_section,
            rating="5.0",
            review="A focused and collaborative process.",
            reviewer_name="Raihan Karim",
            reviewer_title="Founder",
            company="Pulse Health",
            sort_order=2,
        )
        ClientReview.objects.create(
            client_reviews_section=reviews_section,
            rating="5.0",
            review="Durbar transformed our digital product.",
            reviewer_name="Nasimul Huda",
            reviewer_title="CEO",
            company="Morrow Labs",
            sort_order=1,
        )

        response = self.client.get(reverse("landing-page"))
        section = response.json()["data"]["client_reviews_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(section["review_count"], "550+")
        self.assertEqual(section["button_link"], "#")
        self.assertEqual(
            [review["reviewer_name"] for review in section["reviews"]],
            ["Nasimul Huda", "Raihan Karim"],
        )
        self.assertIsNone(section["reviews"][0]["avatar"])


class AppointmentSectionTests(TestCase):
    def test_landing_page_returns_active_appointment_section(self):
        AppointmentSection.objects.create(
            label="Let's talk",
            title="Book an appointment.",
            description="Tell us what you are building.",
            email="hello@durbar.com",
            phone="+880 1712 345 678",
            availability="Sunday - Thursday, 10am - 6pm",
            form_label="Appointment request",
            form_title="Choose a time to start.",
            button_text="Request appointment",
        )

        response = self.client.get(reverse("landing-page"))
        section = response.json()["data"]["appointment_section"]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(section["email"], "hello@durbar.com")
        self.assertEqual(section["form_title"], "Choose a time to start.")
