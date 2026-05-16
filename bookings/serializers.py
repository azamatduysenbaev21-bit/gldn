from rest_framework import serializers
from .models import Booking
from halls.serializers import HallSerializer, MenuVariantSerializer
from services.serializers import ServiceSerializer

class BookingCreateSerializer(serializers.ModelSerializer):
    service_ids = serializers.ListField(
        child=serializers.IntegerField(), write_only=True, required=False, default=[]
    )

    class Meta:
        model = Booking
        fields = [
            'guest_name', 'guest_phone', 'hall', 'date', 'time_slot',
            'menu_variant', 'guest_count', 'total_price', 'notes', 'service_ids'
        ]

    def validate(self, data):
        hall = data.get('hall')
        date = data.get('date')
        time_slot = data.get('time_slot')
        guest_count = data.get('guest_count')

        # Check capacity
        if hall and guest_count > hall.capacity:
            raise serializers.ValidationError(f'Zal sig\'imi {hall.capacity} kishi. Siz {guest_count} kishi kiritdingiz.')

        if Booking.objects.filter(hall=hall, date=date, time_slot=time_slot, status='confirmed').exists():
            raise serializers.ValidationError('Bu vaqtda zal allaqachon band!')
        return data

    def create(self, validated_data):
        service_ids = validated_data.pop('service_ids', [])
        booking = Booking.objects.create(**validated_data)
        if service_ids:
            booking.services.set(service_ids)
        return booking

class BookingDetailSerializer(serializers.ModelSerializer):
    hall = HallSerializer(read_only=True)
    menu_variant = MenuVariantSerializer(read_only=True)
    services = ServiceSerializer(many=True, read_only=True)
    time_slot_display = serializers.CharField(source='get_time_slot_display', read_only=True)

    class Meta:
        model = Booking
        fields = '__all__'
