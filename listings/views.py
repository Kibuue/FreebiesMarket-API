from rest_framework import viewsets, permissions, filters 
from django_filters.rest_framework import DjangoFilterBackend 
from .models import Listing
from .serializers import ListingSerializer
from .permissions import IsOwnerOrReadOnly

class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all().order_by('-created_at')
    serializer_class = ListingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    
    # NEW: Configure Filtering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    
    # 1. Exact match filtering (e.g. ?category=TECH)
    filterset_fields = ['category', 'listing_type', 'status']
    
    # 2. Text Search (e.g. ?search=iphone)
    search_fields = ['title', 'description']

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)