from rest_framework import serializers
from .models import Bid

class BidSerializer(serializers.ModelSerializer):
    bidder_username = serializers.ReadOnlyField(source='bidder.username')

    class Meta:
        model = Bid
        fields = ['id', 'listing', 'bidder_username', 'pitch', 'status', 'created_at']
        read_only_fields = [] 

    def validate(self, data):
        user = self.context['request'].user
        listing = data.get('listing', self.instance.listing if self.instance else None)

        # 1. SKIP validation if we are just UPDATING (e.g. accepting a bid)
        if self.instance:
            return data

        # 2. CREATE LOGIC: Enforce these rules only when making a NEW bid
        
        # Check duplicates
        if Bid.objects.filter(bidder=user, listing=listing).exists():
            raise serializers.ValidationError("You have already placed a bid on this listing.")
            
        # Check self-bidding
        if listing.owner == user:
            raise serializers.ValidationError("You cannot bid on your own listing.")
            
        return data