from rest_framework import serializers
from .models import Listing

class ListingSerializer(serializers.ModelSerializer):
    # Read_only field to see the username, not just the ID
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Listing
        fields = ['id', 'owner', 'owner_username', 'title', 'description', 
                  'listing_type', 'category', 'status', 'image', 'created_at']
        # 'owner' is automatically handled by the backend, so we usually mark it read_only 
        # in the logic layer, but for now we list it to see the data.
        read_only_fields = ['owner']