import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from halls.models import Hall, MenuVariant

def seed_menus():
    halls = Hall.objects.all()
    
    menus_data = [
        {
            'name': 'Standard Menyu',
            'description': 'An\'anaviy o\'zbek taomlari: Palov, sho\'rva, somsa va meva-chevalar.',
            'price_per_person': 25.0,
        },
        {
            'name': 'Premium Menyu',
            'description': 'Yevropa va milliy taomlar uyg\'unligi: Steyk, baliq, qazi va maxsus desertlar.',
            'price_per_person': 45.0,
        },
        {
            'name': 'VIP Menyu',
            'description': 'Eksklyuziv taomlar to\'plami: Dengiz mahsulotlari, xorijiy delikateslar va premium xizmat.',
            'price_per_person': 75.0,
        }
    ]

    for hall in halls:
        print(f"Seeding menus for {hall.name}...")
        for data in menus_data:
            MenuVariant.objects.get_or_create(
                hall=hall,
                name=data['name'],
                defaults={
                    'description': data['description'],
                    'price_per_person': data['price_per_person']
                }
            )
    print("Seeding completed!")

if __name__ == '__main__':
    seed_menus()
