import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from halls.models import Hall, MenuVariant
from services.models import Category, Service

def seed():
    # Cleanup
    Hall.objects.all().delete()
    Category.objects.all().delete()
    Service.objects.all().delete()
    MenuVariant.objects.all().delete()
    
    # Halls
    h1 = Hall.objects.create(
        name="Royal Hall",
        description="G'aroyib va hashamatli zal, katta to'ylar uchun mos.",
        capacity=500,
    )
    h2 = Hall.objects.create(
        name="Crystal Hall",
        description="Zamonaviy dizayn va yorqin chiroqlar bilan jihozlangan zal.",
        capacity=300,
    )
    h3 = Hall.objects.create(
        name="Diamond Room",
        description="Kichikroq, lekin juda shinam va premium zal.",
        capacity=150,
    )

    # Menu Variants for Royal Hall
    MenuVariant.objects.create(hall=h1, name="Royal VIP Menu", price_per_person=150, description="Elite service with multiple courses")
    MenuVariant.objects.create(hall=h1, name="Standard Menu", price_per_person=80, description="Traditional Uzbek cuisine")

    # Menu Variants for Crystal Hall
    MenuVariant.objects.create(hall=h2, name="Crystal Menu", price_per_person=100, description="Modern fusion menu")

    # Menu Variants for Diamond Room
    MenuVariant.objects.create(hall=h3, name="Elite Circle Menu", price_per_person=120, description="Intimate premium dining")

    # Categories
    cat_host = Category.objects.create(name="Boshlovchilar", icon="mic")
    cat_artist = Category.objects.create(name="Artistlar", icon="music_note")
    cat_decor = Category.objects.create(name="Dekoratciya", icon="brush")
    cat_table = Category.objects.create(name="Dasturxon & Stol", icon="restaurant")
    cat_car = Category.objects.create(name="Kortej", icon="directions_car")

    # Services
    # Hosts
    Service.objects.create(category=cat_host, name="Alijon Karimov", price=200, description="Tajribali boshlovchi, quvnoq kayfiyat.")
    Service.objects.create(category=cat_host, name="Zuhra opa", price=150, description="Klassik uslubdagi boshlovchi.")

    # Artists
    Service.objects.create(category=cat_artist, name="Shohruxhon", price=800, description="Estrada yulduzi.")
    Service.objects.create(category=cat_artist, name="Rayhon", price=1000, description="Mashhur xonanda.")
    Service.objects.create(category=cat_artist, name="Uzmir & Mira", price=500, description="Yoshlarbop duet.")

    # Decor
    Service.objects.create(category=cat_decor, name="Gold Style", price=300, description="Oltin rangli bezaklar.")
    Service.objects.create(category=cat_decor, name="Flowers Bloom", price=450, description="Jonli gullar bilan bezatish.")

    # Table
    Service.objects.create(category=cat_table, name="Standard VIP", price=100, description="Sifatli dasturxon.")
    Service.objects.create(category=cat_table, name="Royal VIP", price=250, description="Eng yuqori darajadagi dasturxon.")

    # Cars
    Service.objects.create(category=cat_car, name="Rolls Royce Ghost", price=500, description="Oq rangli lyuks sedan.")
    Service.objects.create(category=cat_car, name="Mercedes S-Class (W222)", price=200, description="Komfortli va xavfsiz.")
    Service.objects.create(category=cat_car, name="Gelendvagen (3 ta)", price=400, description="Kortej uchun qora rangli jip.")

    print("Data seeded successfully!")

if __name__ == "__main__":
    seed()
