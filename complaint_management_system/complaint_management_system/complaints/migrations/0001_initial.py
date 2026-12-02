# Generated for the CampusCare classroom project.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Complaint",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("subject", models.CharField(max_length=150)),
                ("category", models.CharField(choices=[("Academic", "Academic"), ("Infrastructure", "Infrastructure"), ("Hostel", "Hostel"), ("Transport", "Transport"), ("Other", "Other")], max_length=30)),
                ("description", models.TextField()),
                ("status", models.CharField(choices=[("Submitted", "Submitted"), ("In Progress", "In Progress"), ("Resolved", "Resolved"), ("Rejected", "Rejected")], default="Submitted", max_length=20)),
                ("admin_response", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="complaints", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
