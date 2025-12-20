from rest_framework import viewsets, permissions # standard permissions
from .models import Listing
from .serializers import ListingSerializer
from .permissions import IsOwnerOrReadOnly # <--- Import our new custom permission

class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all().order_by('-created_at')
    serializer_class = ListingSerializer

    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)