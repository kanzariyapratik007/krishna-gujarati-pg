from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import RoomType, HouseRule, Amenity, Booking, ContactMessage, Gallery
from .notifications import send_booking_confirmation_to_user, send_admin_notification

def home(request):
    room_types = RoomType.objects.all()
    amenities = Amenity.objects.all()
    rules = HouseRule.objects.all()
    gallery_images = Gallery.objects.all()[:6]
    
    context = {
        'room_types': room_types,
        'amenities': amenities,
        'rules': rules,
        'gallery_images': gallery_images,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/home.html', context)

def rooms(request):
    room_types = RoomType.objects.all()
    context = {
        'room_types': room_types,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/rooms.html', context)

def room_detail(request, sharing_type):
    room_type = get_object_or_404(RoomType, sharing_type=sharing_type)
    amenities = Amenity.objects.all()
    
    # Features ને લિસ્ટમાં કન્વર્ટ કરો
    features_list = room_type.features.split('\n') if room_type.features else []
    
    context = {
        'room_type': room_type,
        'amenities': amenities,
        'features_list': features_list,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/room_detail.html', context)

def booking(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        room_type_id = request.POST.get('room_type')
        check_in_date = request.POST.get('check_in_date')
        special_requests = request.POST.get('special_requests', '')
        
        try:
            room_type = RoomType.objects.get(id=room_type_id)
            
            # Create booking
            booking = Booking.objects.create(
                name=name,
                email=email,
                phone=phone,
                room_type=room_type,
                check_in_date=check_in_date,
                special_requests=special_requests,
                status='pending',
                booking_date=timezone.now()
            )
            
            # Send email to user
            user_email_sent = send_booking_confirmation_to_user(booking)
            
            # Send notification to admin
            admin_email_sent = send_admin_notification(booking)
            
            # Success message
            messages.success(request, '✅ Booking request submitted successfully!')
            
            if user_email_sent:
                messages.info(request, f'📧 Confirmation email sent to {email}')
            else:
                messages.warning(request, '⚠️ Email could not be sent. We will contact you soon.')
                
        except Exception as e:
            messages.error(request, f'❌ Error in booking: {str(e)}')
            
        return redirect('home')
    
    room_types = RoomType.objects.filter(available_rooms__gt=0)
    context = {
        'room_types': room_types,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/booking.html', context)

def gallery(request):
    images = Gallery.objects.all()
    context = {
        'images': images,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/gallery.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message_text = request.POST.get('message')
        
        # મેસેજ સેવ કરો
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message_text
        )
        
        messages.success(request, 'તમારો સંદેશ મોકલવામાં આવ્યો છે. અમે ટૂંક સમયમાં તમારો સંપર્ક કરીશું!')
        return redirect('contact')
    
    context = {'current_year': timezone.now().year}
    return render(request, 'pg_app/contact.html', context)

def about(request):
    context = {'current_year': timezone.now().year}
    return render(request, 'pg_app/about.html', context)

def rules(request):
    rules = HouseRule.objects.all()
    context = {
        'rules': rules,
        'current_year': timezone.now().year,
    }
    return render(request, 'pg_app/rules.html', context)