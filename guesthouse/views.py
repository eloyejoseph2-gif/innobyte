from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Room, Gallery, ContactMessage
from .forms import ContactForm

def home(request):
    rooms = Room.objects.filter(is_available=True)[:3]  # Featured rooms
    galleries = Gallery.objects.all()[:6]  # Some gallery images for home
    context = {
        'rooms': rooms,
        'galleries': galleries,
    }
    return render(request, 'guesthouse/home.html', context)

def about(request):
    return render(request, 'guesthouse/about.html')

def services(request):
    return render(request, 'guesthouse/services.html')

def rooms(request):
    room_type = request.GET.get('type')
    ac_type = request.GET.get('ac')
    rooms = Room.objects.filter(is_available=True)
    if room_type:
        rooms = rooms.filter(room_type=room_type)
    if ac_type:
        rooms = rooms.filter(ac_type=ac_type)
    context = {
        'rooms': rooms,
        'room_type': room_type,
        'ac_type': ac_type,
    }
    return render(request, 'guesthouse/rooms.html', context)

def gallery(request):
    gallery_images = [
        ('ayodhya.webp', 'Ayodhya', 'Beautiful view of Ayodhya'),
        ('baranti.webp', 'Baranti Lake', 'Serene lake in Baranti'),
        ('mithonDam.webp', 'Mithon Dam', 'Majestic Mithon Dam'),
        ('palash.webp', 'Palash Flowers', 'Colorful Palash flowers'),
        ('flower.jpg', 'Garden Flowers', 'Blooming flowers in the garden'),
        ('1.jpg', 'Scenic View', 'Breathtaking landscape'),
        ('large.jpg', 'Large View', 'Expansive scenic view'),
        ('small.jpg', 'Small View', 'Intimate landscape view'),
        ('out.jpg', 'Outdoor View', 'Beautiful outdoor scenery'),
    ]
    context = {
        'gallery_images': gallery_images,
    }
    return render(request, 'guesthouse/gallery.html', context)

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')
    else:
        form = ContactForm()
    context = {
        'form': form,
    }
    return render(request, 'guesthouse/contact.html', context)

def whatsapp_redirect(request, room_id=None):
    base_url = "https://wa.me/91XXXXXXXXXX?text=Hello%20I%20would%20like%20to%20book%20a%20room%20at%20Kingsukh%20Guest%20House"
    if room_id:
        try:
            room = Room.objects.get(id=room_id)
            message = f"{base_url}%20Room:%20{room.name}"
        except Room.DoesNotExist:
            message = base_url
    else:
        message = base_url
    return redirect(message)
