from django.db import migrations, models
import django.db.models.deletion


def prepare_singleton_hero(apps, schema_editor):
    HeroSection = apps.get_model("page", "HeroSection")
    first_hero = HeroSection.objects.order_by("pk").first()

    if first_hero:
        HeroSection.objects.exclude(pk=first_hero.pk).delete()


def migrate_legacy_image(apps, schema_editor):
    HeroSection = apps.get_model("page", "HeroSection")
    FounderImage = apps.get_model("page", "FounderImage")
    hero_section = HeroSection.objects.order_by("pk").first()

    if hero_section and hero_section.image:
        FounderImage.objects.create(
            hero_section=hero_section,
            image=hero_section.image,
            sort_order=0,
        )


class Migration(migrations.Migration):

    dependencies = [
        ("page", "0010_delete_contactmessage_delete_contactsection_and_more"),
    ]

    operations = [
        migrations.RunPython(prepare_singleton_hero, migrations.RunPython.noop),
        migrations.AddField(
            model_name="herosection",
            name="label",
            field=models.CharField(blank=True, default="", max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="herosection",
            name="primary_button_link",
            field=models.CharField(default="/appointments/", max_length=500),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="herosection",
            name="primary_button_text",
            field=models.CharField(default="Book an appointment", max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="herosection",
            name="secondary_button_link",
            field=models.CharField(blank=True, default="", max_length=500),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="herosection",
            name="secondary_button_text",
            field=models.CharField(blank=True, default="", max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="herosection",
            name="singleton_key",
            field=models.BooleanField(default=True, editable=False, unique=True),
        ),
        migrations.AlterField(
            model_name="herosection",
            name="description",
            field=models.TextField(blank=True),
        ),
        migrations.CreateModel(
            name="FounderImage",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "image",
                    models.ImageField(upload_to="hero_images/founders/"),
                ),
                ("sort_order", models.PositiveIntegerField(default=0)),
                (
                    "hero_section",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="founder_images",
                        to="page.herosection",
                    ),
                ),
            ],
            options={
                "ordering": ("sort_order", "id"),
            },
        ),
        migrations.RunPython(migrate_legacy_image, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="herosection",
            name="image",
        ),
    ]
