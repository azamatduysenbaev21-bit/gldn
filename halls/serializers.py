from rest_framework import serializers
from .models import Hall, MenuVariant

class MenuVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuVariant
        fields = '__all__'

class HallSerializer(serializers.ModelSerializer):
    menus = MenuVariantSerializer(many=True, read_only=True)

    class Meta:
        model = Hall
        fields = '__all__'
