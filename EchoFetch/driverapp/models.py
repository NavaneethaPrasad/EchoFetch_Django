from django.db import models

# Create your models here.

class DriverLogin(models.Model):
    driver_id = models.AutoField(primary_key=True)
    driver_name = models.CharField(max_length=100)
    driver_email = models.EmailField(unique=True)
    driver_phone = models.CharField(max_length=15)
    driver_password = models.CharField(max_length=100)  # In production, hash this!
    license_number = models.CharField(max_length=50)
    profile_picture = models.ImageField(upload_to='driver_documents/', blank=True, null=True)
    license_photo = models.ImageField(upload_to='driver_documents/license_photos/')

    class Meta:
        db_table="driver_login"
    def __str__(self):
        return self.name
