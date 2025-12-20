from rest_framework import serializers
from .models import Bid

class BidSerializer(serializers.ModelSerializer):
    bidder_username = serializers.ReadOnlyField(source='bidder.username')

    class Meta:
        model = Bid
        fields = ['id', 'listing', 'bidder_username', 'pitch', 'status', 'created_at']
        read_only_fields = ['status'] # Only the owner can change status (handled later)

    def validate(self, data):
        # Custom validation to check duplicates before saving
        user = self.context['request'].user
        listing = data['listing']
        
        # Check if this user already has a bid for this listing
        if Bid.objects.filter(bidder=user, listing=listing).exists():
            raise serializers.ValidationError("You have already placed a bid on this listing.")
            
        # Check if user is bidding on their own item
        if listing.owner == user:
            raise serializers.ValidationError("You cannot bid on your own listing.")
            
        return data