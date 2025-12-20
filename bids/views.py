from rest_framework import viewsets, permissions
from .models import Bid
from .serializers import BidSerializer

class BidViewSet(viewsets.ModelViewSet):
    queryset = Bid.objects.all()
    serializer_class = BidSerializer
    permission_classes = [permissions.IsAuthenticated] # You must be logged in to bid

    def perform_create(self, serializer):
        # Automatically set the bidder to the current user
        serializer.save(bidder=self.request.user)