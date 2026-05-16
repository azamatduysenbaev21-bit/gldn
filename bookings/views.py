from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Booking
from .serializers import BookingCreateSerializer, BookingDetailSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    permission_classes = [AllowAny]

    def get_serializer_class(self):
        if self.action == 'create':
            return BookingCreateSerializer
        return BookingDetailSerializer

    @action(detail=False, methods=['get'], url_path='availability/(?P<hall_id>[^/.]+)')
    def check_availability(self, request, hall_id=None):
        """
        Check booked slots for a hall in a date range.
        Query params: month (YYYY-MM)
        Returns: list of {date, time_slot} that are already booked.
        """
        month = request.query_params.get('month')
        if not month:
            return Response({'error': 'month parameter required (YYYY-MM)'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            year, m = month.split('-')
            bookings = Booking.objects.filter(
                hall_id=hall_id,
                date__year=int(year),
                date__month=int(m),
                status='confirmed',
            ).values('date', 'time_slot')

            booked = [{'date': str(b['date']), 'time_slot': b['time_slot']} for b in bookings]
            return Response(booked)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
