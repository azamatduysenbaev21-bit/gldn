from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100) # Artist, Host, Car, Decoration, Table Style, etc.
    icon = models.CharField(max_length=50, null=True, blank=True) # Icon name for Flutter

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Service(models.Model):
    category = models.ForeignKey(Category, related_name='services', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    image = models.ImageField(upload_to='services/', null=True, blank=True)

    def __str__(self):
        return f"{self.category.name}: {self.name}"
