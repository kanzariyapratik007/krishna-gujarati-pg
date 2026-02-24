from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class RoomType(models.Model):
    SHARING_CHOICES = [
        (2, 'Double Sharing'),
        (3, 'Triple Sharing'),
        (4, 'Four Sharing'),
    ]
    
    sharing_type = models.IntegerField(choices=SHARING_CHOICES, unique=True)
    price_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    total_rooms = models.IntegerField(default=5)
    available_rooms = models.IntegerField(default=5)
    description = models.TextField()
    features = models.TextField(help_text="ખાસ વિશેષતાઓ (Workspace, Balcony, Private Bathroom)")
    image = models.ImageField(upload_to='room_images/', null=True, blank=True)
    
    def __str__(self):
        room_names = {2: "ડબલ શેરિંગ", 3: "ટ્રિપલ શેરિંગ", 4: "ફોર શેરિંગ"}
        return f"{room_names[self.sharing_type]} - ₹{self.price_per_month}"
    
    class Meta:
        ordering = ['sharing_type']

class HouseRule(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class", default="fas fa-check-circle")
    is_allowed = models.BooleanField(default=True, help_text="True = Allowed, False = Not Allowed")
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-is_allowed', 'title']

class Amenity(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class")
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    special_requests = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.name} - {self.room_type.sharing_type} Sharing"
    
    def room_type_name(self):
        if self.room_type.sharing_type == 2:
            return "Double Sharing"
        elif self.room_type.sharing_type == 3:
            return "Triple Sharing"
        else:
            return "Four Sharing"
    
    class Meta:
        ordering = ['-booking_date']

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Message from {self.name} - {self.created_date}"
    
    class Meta:
        ordering = ['-created_date']

class Gallery(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    uploaded_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = 'Gallery'
        ordering = ['-uploaded_date']