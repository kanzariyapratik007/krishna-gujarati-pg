from django.core.mail import EmailMultiAlternatives
from django.conf import settings
import requests

def send_booking_confirmation_to_user(booking):
    """
    બુકિંગ કરનાર યુઝરને કન્ફર્મેશન Email મોકલો
    """
    subject = f'Booking Confirmation - Krishna Gujarati PG'
    
    # Room type text
    if booking.room_type.sharing_type == 2:
        room_type_text = "Double Sharing"
    elif booking.room_type.sharing_type == 3:
        room_type_text = "Triple Sharing"
    else:
        room_type_text = "Four Sharing"
    
    # Email HTML Template for User
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f9f9f9;
            }}
            .header {{
                background: linear-gradient(135deg, #8B4513, #D2691E);
                color: white;
                padding: 30px 20px;
                text-align: center;
                border-radius: 10px 10px 0 0;
            }}
            .header h1 {{
                margin: 0;
                color: #FFD700;
                font-size: 28px;
            }}
            .header p {{
                margin: 10px 0 0;
                color: #fff;
            }}
            .content {{
                background: white;
                padding: 30px;
                border-radius: 0 0 10px 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            .greeting {{
                font-size: 18px;
                margin-bottom: 20px;
            }}
            .details {{
                background: #f5f5f5;
                padding: 25px;
                border-radius: 8px;
                margin: 20px 0;
                border-left: 4px solid #8B4513;
            }}
            .detail-row {{
                display: flex;
                margin-bottom: 12px;
                border-bottom: 1px solid #eee;
                padding-bottom: 8px;
            }}
            .label {{
                font-weight: bold;
                width: 140px;
                color: #8B4513;
            }}
            .value {{
                flex: 1;
                color: #333;
            }}
            .room-badge {{
                display: inline-block;
                background: #8B4513;
                color: #FFD700;
                padding: 5px 15px;
                border-radius: 20px;
                font-size: 14px;
                font-weight: bold;
            }}
            .status-box {{
                background: #d4edda;
                color: #155724;
                padding: 12px;
                border-radius: 8px;
                text-align: center;
                margin: 20px 0;
                border: 1px solid #c3e6cb;
            }}
            .info-box {{
                background: #fff3cd;
                color: #856404;
                padding: 15px;
                border-radius: 8px;
                margin: 20px 0;
                border: 1px solid #ffeeba;
            }}
            .button {{
                display: inline-block;
                background: linear-gradient(135deg, #FFD700, #FFA500);
                color: #8B4513;
                padding: 12px 30px;
                text-decoration: none;
                border-radius: 25px;
                font-weight: bold;
                margin: 20px 5px;
            }}
            .button:hover {{
                background: linear-gradient(135deg, #FFA500, #FFD700);
            }}
            .contact-info {{
                background: #e9ecef;
                padding: 20px;
                border-radius: 8px;
                margin-top: 20px;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                padding-top: 20px;
                border-top: 2px solid #FFD700;
                color: #666;
                font-size: 14px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🏠 Krishna Gujarati PG</h1>
                <p>Your Home Away from Home in Bangalore</p>
            </div>
            
            <div class="content">
                <div class="greeting">
                    <h3>Dear {booking.name},</h3>
                    <p>Thank you for choosing Krishna Gujarati PG! Your booking request has been received successfully.</p>
                </div>
                
                <div class="status-box">
                    <strong>Booking Status: Pending</strong>
                    <p style="margin:5px 0 0; font-size:14px;">We will confirm your booking within 24 hours.</p>
                </div>
                
                <h4 style="color: #8B4513;">📋 Your Booking Details:</h4>
                <div class="details">
                    <div class="detail-row">
                        <span class="label">Booking ID:</span>
                        <span class="value"><strong>#{booking.id}</strong></span>
                    </div>
                    <div class="detail-row">
                        <span class="label">👤 Name:</span>
                        <span class="value"><strong>{booking.name}</strong></span>
                    </div>
                    <div class="detail-row">
                        <span class="label">📧 Email:</span>
                        <span class="value">{booking.email}</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">📱 Phone:</span>
                        <span class="value">{booking.phone}</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">🛏️ Room Type:</span>
                        <span class="value">
                            <span class="room-badge">
                                {room_type_text}
                            </span>
                        </span>
                    </div>
                    <div class="detail-row">
                        <span class="label">💰 Price:</span>
                        <span class="value"><strong>₹{booking.room_type.price_per_month}/month</strong></span>
                    </div>
                    <div class="detail-row">
                        <span class="label">📅 Check-in Date:</span>
                        <span class="value">{booking.check_in_date}</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">📝 Special Requests:</span>
                        <span class="value">{booking.special_requests or 'No special requests'}</span>
                    </div>
                </div>
                
                <div class="info-box">
                    <h4 style="margin-top:0;">📌 Next Steps:</h4>
                    <ol style="margin-bottom:0;">
                        <li>We will review your booking request</li>
                        <li>You will receive a confirmation call within 24 hours</li>
                        <li>Advance payment of ₹1000 is required to confirm</li>
                        <li>Balance payment at check-in</li>
                    </ol>
                </div>
                
                <h4 style="color: #8B4513;">📞 Contact Information:</h4>
                <div class="contact-info">
                    <p><strong>Krishna Gujarati PG</strong><br>
                    No. 282/366, CNR Layout Main Road,<br>
                    Near Kanti Sweets, Nanjappa Garden,<br>
                    Bangalore - 560043</p>
                    
                    <p>
                        <span style="margin-right:20px;">📞 +91 97428 45442</span>
                        <span>📧 info@krishnagujaratipg.com</span>
                    </p>
                    
                    <div style="text-align: center; margin-top: 15px;">
                        <a href="tel:+919742845442" class="button" style="padding:8px 20px; font-size:14px;">📞 Call Us</a>
                        <a href="https://wa.me/919742845442?text=Hello!%20I%20have%20booked%20a%20room.%20Booking%20ID:%20{booking.id}" class="button" style="padding:8px 20px; font-size:14px;" target="_blank">💬 WhatsApp</a>
                    </div>
                </div>
                
                <div style="text-align: center;">
                    <a href="http://127.0.0.1:8000/" class="button">Visit Our Website</a>
                </div>
                
                <div class="footer">
                    <p>Thank you for choosing Krishna Gujarati PG!</p>
                    <p style="font-size:12px;">This is an automated message. Please do not reply to this email.</p>
                    <p>&copy; 2024 Krishna Gujarati PG. All rights reserved.</p>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Plain text version (for email clients that don't support HTML)
    text_message = f"""
    Krishna Gujarati PG - Booking Confirmation
    
    Dear {booking.name},
    
    Thank you for choosing Krishna Gujarati PG! Your booking request has been received successfully.
    
    Booking Status: Pending (We will confirm within 24 hours)
    
    Your Booking Details:
    ---------------------
    Booking ID: #{booking.id}
    Name: {booking.name}
    Email: {booking.email}
    Phone: {booking.phone}
    Room Type: {room_type_text}
    Price: ₹{booking.room_type.price_per_month}/month
    Check-in Date: {booking.check_in_date}
    Special Requests: {booking.special_requests or 'None'}
    
    Next Steps:
    1. We will review your booking request
    2. You will receive a confirmation call within 24 hours
    3. Advance payment of ₹1000 is required to confirm
    4. Balance payment at check-in
    
    Contact Information:
    Krishna Gujarati PG
    No. 282/366, CNR Layout Main Road, Near Kanti Sweets, Bangalore - 560043
    Phone: +91 97428 45442
    Email: info@krishnagujaratipg.com
    
    Thank you for choosing Krishna Gujarati PG!
    """
    
    try:
        # Send email
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_message,
            from_email=settings.EMAIL_HOST_USER,
            to=[booking.email],
        )
        email.attach_alternative(html_message, "text/html")
        email.send()
        
        print(f"✅ Email sent successfully to {booking.email}")
        return True
    except Exception as e:
        print(f"❌ Email error: {e}")
        return False

def send_admin_notification(booking):
    """
    એડમિનને નોટિફિકેશન મોકલો
    """
    subject = f'🔔 New Booking Request - {booking.name}'
    
    # Room type text
    if booking.room_type.sharing_type == 2:
        room_type_text = "Double Sharing"
    elif booking.room_type.sharing_type == 3:
        room_type_text = "Triple Sharing"
    else:
        room_type_text = "Four Sharing"
    
    html_message = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; }}
            .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
            .header {{ background: #8B4513; color: #FFD700; padding: 20px; text-align: center; border-radius: 10px 10px 0 0; }}
            .content {{ padding: 20px; background: #f9f9f9; border-radius: 0 0 10px 10px; }}
            .details {{ background: white; padding: 15px; border-radius: 5px; }}
            .detail-row {{ margin-bottom: 10px; }}
            .label {{ font-weight: bold; color: #8B4513; }}
            .button {{
                display: inline-block;
                background: #8B4513;
                color: #FFD700;
                padding: 10px 20px;
                text-decoration: none;
                border-radius: 5px;
                margin: 10px 5px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>🔔 New Booking Request</h2>
            </div>
            <div class="content">
                <div class="details">
                    <div class="detail-row"><span class="label">Booking ID:</span> #{booking.id}</div>
                    <div class="detail-row"><span class="label">Name:</span> {booking.name}</div>
                    <div class="detail-row"><span class="label">Email:</span> {booking.email}</div>
                    <div class="detail-row"><span class="label">Phone:</span> {booking.phone}</div>
                    <div class="detail-row"><span class="label">Room Type:</span> {room_type_text}</div>
                    <div class="detail-row"><span class="label">Check-in Date:</span> {booking.check_in_date}</div>
                    <div class="detail-row"><span class="label">Booking Time:</span> {booking.booking_date}</div>
                </div>
                
                <div style="text-align: center; margin-top: 20px;">
                    <a href="http://127.0.0.1:8000/admin/pg_app/booking/{booking.id}/change/" class="button">View in Admin</a>
                    <a href="https://wa.me/919742845442?text=Hello!%20I%20want%20to%20confirm%20booking%20for%20{booking.name}%20(Booking%20ID:%20{booking.id})" class="button" target="_blank">Contact via WhatsApp</a>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    text_message = f"""
    🔔 New Booking Request
    
    Booking ID: #{booking.id}
    Name: {booking.name}
    Email: {booking.email}
    Phone: {booking.phone}
    Room Type: {room_type_text}
    Check-in Date: {booking.check_in_date}
    
    Please check admin panel for more details.
    """
    
    try:
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_message,
            from_email=settings.EMAIL_HOST_USER,
            to=[settings.ADMIN_EMAIL],
        )
        email.attach_alternative(html_message, "text/html")
        email.send()
        print(f"✅ Admin notification sent")
        return True
    except Exception as e:
        print(f"❌ Admin email error: {e}")
        return False