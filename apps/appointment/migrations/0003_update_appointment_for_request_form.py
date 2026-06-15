from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("appointment", "0002_alter_appointment_phone_number_and_more"),
    ]

    operations = [
        migrations.RenameField(
            model_name="appointment",
            old_name="preferred_date",
            new_name="date",
        ),
        migrations.RemoveField(
            model_name="appointment",
            name="phone_number",
        ),
        migrations.RemoveField(
            model_name="appointment",
            name="preferred_time",
        ),
        migrations.RemoveField(
            model_name="appointment",
            name="status",
        ),
        migrations.AlterField(
            model_name="appointment",
            name="service",
            field=models.CharField(
                choices=[
                    ("Web Development", "Web Development"),
                    ("Mobile App Development", "Mobile App Development"),
                    ("Brand and Marketing", "Brand and Marketing"),
                    ("Full Package", "Full Package"),
                ],
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name="appointment",
            name="is_active",
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name="appointment",
            name="is_responded",
            field=models.BooleanField(default=False),
        ),
        migrations.AlterModelOptions(
            name="appointment",
            options={"ordering": ("-created_at",)},
        ),
    ]
