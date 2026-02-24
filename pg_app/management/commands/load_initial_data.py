from django.core.management.base import BaseCommand
from pg_app.models import RoomType, HouseRule, Amenity

class Command(BaseCommand):
    help = 'લોડ કરો શરૂઆતનો ડેટા'

    def handle(self, *args, **options):
        # રૂમના પ્રકારો ઉમેરો
        rooms = [
            {
                'sharing_type': 2,
                'price_per_month': 11000,
                'description': 'ડબલ શેરિંગ રૂમ વ્યવસાયિક પ્રવાસીઓ માટે ઉત્તમ છે. તેમાં વર્કસ્પેસ (ડેસ્ક અને ખુરશી) શામેલ છે.',
                'features': 'વર્કસ્પેસ (ડેસ્ક અને ખુરશી)\nપ્રવાસી વ્યાવસાયિકો માટે ઉત્તમ',
                'total_rooms': 5,
                'available_rooms': 5
            },
            {
                'sharing_type': 3,
                'price_per_month': 9000,
                'description': 'ટ્રિપલ શેરિંગ રૂમ ખાનગી બાલ્કની સાથે આવે છે જ્યાં મહેમાનો આરામ કરી શકે છે.',
                'features': 'ખાનગી બાલ્કની\nઆરામ કરવા માટે સરસ જગ્યા',
                'total_rooms': 6,
                'available_rooms': 6
            },
            {
                'sharing_type': 4,
                'price_per_month': 7500,
                'description': 'ફોર શેરિંગ રૂમ ખાનગી બાથરૂમ સાથે આવે છે જે ગોપનીયતા સુનિશ્ચિત કરે છે.',
                'features': 'ખાનગી બાથરૂમ (એન-સ્યુટ)\nશાવર, શૌચાલય અને સિંક',
                'total_rooms': 8,
                'available_rooms': 8
            },
        ]
        
        for room_data in rooms:
            RoomType.objects.get_or_create(
                sharing_type=room_data['sharing_type'],
                defaults=room_data
            )
        
        # ઘરના નિયમો ઉમેરો
        rules = [
            {'title': 'મુલાકાતીઓ', 'description': 'મુલાકાતીઓને અંદર આવવાની છૂટ છે.', 'is_allowed': True},
            {'title': 'નોન-વેજ ફૂડ', 'description': 'નોન-વેજ ફૂડ ની મનાઈ છે.', 'is_allowed': False},
            {'title': 'વિરોધી જાતિ', 'description': 'વિરોધી જાતિને અંદર આવવાની મંજૂરી નથી.', 'is_allowed': False},
            {'title': 'ધૂમ્રપાન', 'description': 'ધૂમ્રપાન ની સખત મનાઈ છે.', 'is_allowed': False},
            {'title': 'દારૂ', 'description': 'દારૂ ની સખત મનાઈ છે.', 'is_allowed': False},
            {'title': 'મોટેથી સંગીત', 'description': 'મોટેથી સંગીત ની છૂટ છે (યોગ્ય સમયે).', 'is_allowed': True},
            {'title': 'પાર્ટી', 'description': 'પાર્ટી કરવાની છૂટ છે (મર્યાદામાં).', 'is_allowed': True},
        ]
        
        for rule_data in rules:
            HouseRule.objects.get_or_create(
                title=rule_data['title'],
                defaults=rule_data
            )
        
        # સગવડો ઉમેરો
        amenities = [
            {'name': 'પાર્કિંગ', 'icon': 'fas fa-parking'},
            {'name': 'વાઇ-ફાઇ', 'icon': 'fas fa-wifi'},
            {'name': 'ભોજન', 'icon': 'fas fa-utensils'},
            {'name': 'સુરક્ષા', 'icon': 'fas fa-shield-alt'},
            {'name': 'સફાઈ', 'icon': 'fas fa-broom'},
            {'name': 'પાવર બેકઅપ', 'icon': 'fas fa-bolt'},
            {'name': 'લોન્ડ્રી', 'icon': 'fas fa-tshirt'},
            {'name': 'સીસીટીવી', 'icon': 'fas fa-video'},
        ]
        
        for amenity_data in amenities:
            Amenity.objects.get_or_create(
                name=amenity_data['name'],
                defaults=amenity_data
            )
        
        self.stdout.write(self.style.SUCCESS('શરૂઆતનો ડેટા સફળતાપૂર્વક લોડ થયો!'))