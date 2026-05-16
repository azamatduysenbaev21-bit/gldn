from django.db import models

class Hall(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    capacity = models.IntegerField() # Max capacity of the hall
    image = models.ImageField(upload_to='halls/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class MenuVariant(models.Model):
    hall = models.ForeignKey(Hall, related_name='menus', on_delete=models.CASCADE)
    name = models.CharField(max_length=100) # e.g., "Premium Menu", "Standard Menu"
    description = models.TextField(null=True, blank=True)
    price_per_person = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='menus/', null=True, blank=True)

    def __str__(self):
        return f"{self.hall.name} - {self.name}"
