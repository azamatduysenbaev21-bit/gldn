from django.db import models
from halls.models import Hall, MenuVariant
from services.models import Service

class Booking(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Tasdiqlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    TIME_SLOT_CHOICES = [
        ('morning', 'Ertalabki (08:00 - 15:00)'),
        ('evening', 'Kechki (17:00 - 00:00)'),
    ]

    # Guest info
    guest_name = models.CharField(max_length=100, verbose_name='Mijoz ismi')
    guest_phone = models.CharField(max_length=20, verbose_name='Telefon raqami')

    # Booking details
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name='bookings', verbose_name='Zal')
    date = models.DateField(verbose_name='Sana')
    time_slot = models.CharField(max_length=10, choices=TIME_SLOT_CHOICES, default='evening', verbose_name='Vaqt')
    
    menu_variant = models.ForeignKey(MenuVariant, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Dasturxon varianti')
    guest_count = models.IntegerField(default=1, verbose_name='Mehmonlar soni')
    
    services = models.ManyToManyField(Service, related_name='bookings', blank=True, verbose_name='Xizmatlar')
    total_price = models.DecimalField(max_digits=15, decimal_places=2, verbose_name='Jami narx')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed', verbose_name='Holat')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqt')
    notes = models.TextField(null=True, blank=True, verbose_name='Izoh')

    class Meta:
        unique_together = ['hall', 'date', 'time_slot']
        verbose_name = 'Buyurtma'
        verbose_name_plural = 'Buyurtmalar'
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.hall.name} - {self.date} ({self.get_time_slot_display()}) - {self.guest_name}"
