from rest_framework import viewsets, permissions
from .models import Listing
from .serializers import ListingSerializer

class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all().order_by('-created_at')
    serializer_class = ListingSerializer
    
    # Basic permission: You must be logged in to change things, 
    # but anyone can look (Read Only).
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    # This magic method ensures that when a listing is created, 
    # the 'owner' field is automatically set to the currently logged-in user.
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)