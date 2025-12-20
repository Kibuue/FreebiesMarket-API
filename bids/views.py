from rest_framework import viewsets, permissions
from .models import Bid
from .serializers import BidSerializer
from django.db.models import Q

class BidViewSet(viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Custom logic:
        - Listing Owners can see bids on their items.
        - Bidders can see their own bids.
        - No one else sees anything.
        """
        user = self.request.user

        return Bid.objects.filter(
            Q(bidder=user) | Q(listing__owner=user)
        )

    def perform_create(self, serializer):
        serializer.save(bidder=self.request.user)