from django.contrib import admin
from .models import Hall, MenuVariant

class MenuVariantInline(admin.TabularInline):
    model = MenuVariant
    extra = 1

@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity', 'created_at']
    inlines = [MenuVariantInline]

@admin.register(MenuVariant)
class MenuVariantAdmin(admin.ModelAdmin):
    list_display = ['name', 'hall', 'price_per_person']
    list_filter = ['hall']
