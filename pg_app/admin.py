from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import RoomType, HouseRule, Amenity, Booking, ContactMessage, Gallery

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ['sharing_type', 'price_per_month', 'total_rooms', 'available_rooms']
    list_editable = ['price_per_month', 'total_rooms', 'available_rooms']
    list_filter = ['sharing_type']

@admin.register(HouseRule)
class HouseRuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_allowed']
    list_filter = ['is_allowed']
    list_editable = ['is_allowed']

@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'room_type', 'check_in_date', 'status']
    list_filter = ['room_type', 'status', 'check_in_date']
    search_fields = ['name', 'email', 'phone']
    list_editable = ['status']
    date_hierarchy = 'check_in_date'

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_date', 'is_read']
    list_filter = ['is_read', 'created_date']
    search_fields = ['name', 'email', 'message']
    list_editable = ['is_read']
    readonly_fields = ['created_date']

@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['title', 'uploaded_date']
    list_filter = ['uploaded_date']