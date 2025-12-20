from rest_framework import viewsets, permissions, serializers
from .models import Bid
from .serializers import BidSerializer
from django.db.models import Q

class BidViewSet(viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Bid.objects.filter(
            Q(bidder=user) | Q(listing__owner=user)
        )

    def perform_create(self, serializer):
        serializer.save(bidder=self.request.user)

    def perform_update(self, serializer):
        # 1. Get the specific bid being updated
        instance = self.get_object()
        
        # 2. Security Check: Who is trying to edit this?
        # Only the Listing Owner should be able to change the status to ACCEPTED or REJECTED.
        # The Bidder should NOT be able to accept their own bid.
        if self.request.user != instance.listing.owner:
             raise serializers.ValidationError("Only the listing owner can accept or reject bids.")

        # 3. Save the bid status (e.g., set to 'ACCEPTED')
        serializer.save()

        # 4. The Side Effect: Update the Listing
        if instance.status == 'ACCEPTED':
            listing = instance.listing
            listing.status = 'PENDING'
            listing.save()