from django.db import models

# Create your models here.
class UsersLogin(models.Model):
    user_id=models.AutoField(primary_key=True)
    user_name=models.CharField(max_length=255)
    user_address=models.CharField(max_length=255)
    user_email=models.EmailField()
    user_phone=models.CharField(max_length=10)
    user_password=models.CharField(max_length=25)
    user_image = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    class Meta:
        db_table="users_login"

class WastePickup(models.Model):
    PICKUP_TYPES = [
        ('residential', 'Residential'),
        ('bulk', 'Bulk'),
        ('commercial', 'Commercial'),
    ]

    TIME_SLOTS = [
        ('morning', 'Morning (7 AM – 11 AM)'),
        ('afternoon', 'Afternoon (12 PM – 3 PM)'),
        ('evening', 'Evening (4 PM – 7 PM)'),
    ]

    LOCATIONS = [
        ('Pala', 'Pala'),
        ('Karoor', 'Karoor'),
        ('Elikulam', 'Elikulam'),
        ('Nechipuzhoor', 'Nechipuzhoor'),
    ]

    WASTE_TYPES = [
        ('plastic', 'Plastic'),
        ('paper', 'Paper'),
        ('electronic', 'Electronic'),
        ('food', 'Food'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Completed', 'Completed'),
    ]
    # Common Fields
    user = models.ForeignKey(UsersLogin, on_delete=models.CASCADE)
    pickup_id=models.AutoField(primary_key=True)
    pickup_type = models.CharField(max_length=20, choices=PICKUP_TYPES)

    name = models.CharField(max_length=100)
    address = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    description = models.TextField()  # Description of waste or items
    location = models.CharField(max_length=50, choices=LOCATIONS)
    pickup_date = models.DateField()
    time_slot = models.CharField(max_length=20, choices=TIME_SLOTS)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    # Optional fields used only for Residential/Commercial pickups
    waste_types = models.JSONField(blank=True, null=True, help_text="Only for residential/commercial waste types")
    quantity = models.PositiveIntegerField(blank=True, null=True, help_text="Number of waste bags (optional)")

    # Optional image (used for bulk or optional for others)
    image = models.ImageField(upload_to='waste_images/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "waste_pickup"

    def __str__(self):
        return f"{self.pickup_type.title()} Pickup - {self.name} ({self.pickup_date})"