from django.db import models
from django.conf import settings

class Listing(models.Model):
    # Choices for Dropdowns
    TYPE_CHOICES = (
        ('GIVE', 'Give'),
        ('REQUEST', 'Request'),
    )
    
    CATEGORY_CHOICES = (
        ('TECH', 'Tech'),
        ('HOME', 'Home'),
        ('CLOTHING', 'Clothing'),
    )
    
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('PENDING', 'Pending'), # Item has an accepted bid
        ('CLOSED', 'Closed'),   # Transaction complete
    )

    # Core Fields
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='listings'
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    listing_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='GIVE')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='TECH')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='OPEN')
    
    # Media uses Pillow
    image = models.ImageField(upload_to='listings/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.get_listing_type_display()})"