from django.db import models
from django.conf import settings
from listings.models import Listing

class Bid(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
    )

    # Relationships
    listing = models.ForeignKey(
        Listing, 
        on_delete=models.CASCADE, 
        related_name='bids'
    )
    bidder = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='bids'
    )

    # Data
    pitch = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # CONSTRAINT: A user can only place ONE bid per listing.
        unique_together = ['listing', 'bidder']
        ordering = ['-created_at']

    def __str__(self):
        return f"Bid by {self.bidder.username} on {self.listing.title}"