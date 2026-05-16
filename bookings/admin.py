from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['hall', 'date', 'time_slot', 'guest_name', 'guest_phone', 'guest_count', 'menu_variant', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'time_slot', 'hall', 'date']
    search_fields = ['guest_name', 'guest_phone']
    readonly_fields = ['created_at']
    list_editable = ['status']
