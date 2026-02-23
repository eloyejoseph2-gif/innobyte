# Kingsukh Guest House - Project Documentation

## Table of Contents

1. [Project Overview](#project-overview)
2. [Tech Stack](#tech-stack)
3. [Project Structure](#project-structure)
4. [Features](#features)
5. [Data Models](#data-models)
6. [URL Routes](#url-routes)
7. [Views](#views)
8. [Forms](#forms)
9. [Admin Panel](#admin-panel)
10. [Templates](#templates)
11. [Static Files](#static-files)
12. [Custom Template Tags](#custom-template-tags)
13. [Installation & Setup](#installation--setup)
14. [Configuration](#configuration)
15. [Usage Guide](#usage-guide)
16. [Deployment](#deployment)
17. [Customization](#customization)

---

## Project Overview

**Kingsukh Guest House** is a modern, responsive website built with Django for a guest house business. The application provides a complete online presence with room listings, gallery, services information, and a contact form with WhatsApp booking integration.

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Backend Framework | Django 5.1.1 |
| Programming Language | Python 3.x |
| Database | SQLite3 |
| Frontend | HTML5, CSS3, JavaScript |
| CSS Framework | Bootstrap 5 |
| Icons | Font Awesome |
| Animations | AOS (Animate On Scroll) |
| Image Gallery | Lightbox |

---

## Project Structure

```
kingsukh_guesthouse/
├── db.sqlite3                    # SQLite database
├── manage.py                     # Django management script
├── requirements.txt              # Python dependencies
├── README.md                     # Project README
├── TODO.md                       # Project TODO list
├── kingsukh_guesthouse/          # Main Django project
│   ├── __init__.py
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL configuration
│   └── wsgi.py                   # WSGI application
├── guesthouse/                   # Main application
│   ├── __init__.py
│   ├── admin.py                  # Admin configuration
│   ├── forms.py                  # Django forms
│   ├── models.py                 # Database models
│   ├── urls.py                   # App URL patterns
│   ├── views.py                  # View functions
│   ├── migrations/               # Database migrations
│   ├── templatetags/             # Custom template tags
│   │   ├── __init__.py
│   │   └── custom_filters.py
│   ├── static/guesthouse/        # Static files
│   │   ├── css/styles.css
│   │   └── js/scripts.js
│   └── templates/guesthouse/     # HTML templates
│       ├── base.html
│       ├── home.html
│       ├── about.html
│       ├── services.html
│       ├── rooms.html
│       ├── gallery.html
│       └── contact.html
├── photos/                       # Image assets
└── staticfiles/                  # Collected static files
```

---

## Features

### Pages

1. **Home Page** (`/`)
   - Hero section with background image
   - Featured rooms display (top 3 available rooms)
   - Gallery preview (first 6 images)
   - Call-to-action buttons

2. **About Page** (`/about/`)
   - Owner introduction
   - Guest house story
   - Facilities overview

3. **Services Page** (`/services/`)
   - Detailed service offerings
   - Amenities list

4. **Rooms Page** (`/rooms/`)
   - Dynamic room listings
   - Filter by room type (Standard/Deluxe)
   - Filter by AC type (AC/Non-AC)
   - Room details with images
   - Price per night
   - Amenities list
   - WhatsApp booking integration

5. **Gallery Page** (`/gallery/`)
   - Image gallery with lightbox
   - Image descriptions
   - Responsive grid layout

6. **Contact Page** (`/contact/`)
   - Contact form (name, email, phone, message)
   - Google Maps integration
   - WhatsApp contact link
   - Success message after submission

### Functionality

- **Room Booking**: WhatsApp redirect for direct booking
- **Contact Form**: Saves messages to database
- **Image Gallery**: Lightbox functionality for image viewing
- **Room Filtering**: Filter rooms by type and AC availability
- **Admin Panel**: Full Django admin for content management

---

## Data Models

### Room Model

```
python
class Room(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    room_type = models.CharField(max_length=10, choices=[
        ('standard', 'Standard'),
        ('deluxe', 'Deluxe'),
    ])
    ac_type = models.CharField(max_length=10, choices=[
        ('ac', 'AC'),
        ('non_ac', 'Non-AC'),
    ])
    amenities = models.TextField()
    image = models.ImageField(upload_to='rooms/')
    is_available = models.BooleanField(default=True)
```

**Fields:**
- `name`: Room name (max 100 characters)
- `description`: Room description
- `price_per_night`: Price per night in INR
- `room_type`: Standard or Deluxe
- `ac_type`: AC or Non-AC
- `amenities`: Comma-separated list of amenities
- `image`: Room image
- `is_available`: Availability status

---

### Gallery Model

```
python
class Gallery(models.Model):
    title = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
```

**Fields:**
- `title`: Image title (optional)
- `image`: Gallery image
- `description`: Image description (optional)
- `uploaded_at`: Auto-generated upload timestamp

---

### ContactMessage Model

```
python
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
```

**Fields:**
- `name`: Visitor's name
- `email`: Visitor's email
- `phone`: Visitor's phone number
- `message`: Message content
- `created_at`: Auto-generated timestamp

---

## URL Routes

### Main Application URLs (`guesthouse/urls.py`)

| URL Pattern | View | Name | Description |
|-------------|------|------|-------------|
| `/` | `home` | `home` | Home page |
| `/about/` | `about` | `about` | About page |
| `/services/` | `services` | `services` | Services page |
| `/rooms/` | `rooms` | `rooms` | Rooms listing with filtering |
| `/gallery/` | `gallery` | `gallery` | Image gallery |
| `/contact/` | `contact` | `contact` | Contact form |
| `/book/<int:room_id>/` | `whatsapp_redirect` | `book_room` | Book specific room via WhatsApp |
| `/book/` | `whatsapp_redirect` | `book` | General booking via WhatsApp |

### Admin URLs

| URL Pattern | Description |
|-------------|-------------|
| `/admin/` | Django admin panel |
| `/admin/guesthouse/room/` | Manage rooms |
| `/admin/guesthouse/gallery/` | Manage gallery images |
| `/admin/guesthouse/contactmessage/` | View contact messages |

---

## Views

### View Functions (`guesthouse/views.py`)

| View | Functionality |
|------|---------------|
| `home` | Displays featured rooms (3) and gallery preview (6 images) |
| `about` | Renders about page |
| `services` | Renders services page |
| `rooms` | Lists all available rooms with filtering by type and AC |
| `gallery` | Displays gallery images with titles and descriptions |
| `contact` | Handles contact form submission and display |
| `whatsapp_redirect` | Redirects to WhatsApp with pre-filled booking message |

### Room Filtering Logic

The `rooms` view supports two query parameters:
- `type`: Filter by room type (`standard` or `deluxe`)
- `ac`: Filter by AC type (`ac` or `non_ac`)

Example: `/rooms/?type=deluxe&ac=ac`

---

## Forms

### ContactForm (`guesthouse/forms.py`)

```
python
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
```

**Form Fields:**
- `name`: Text input
- `email`: Email input
- `phone`: Text input
- `message`: Textarea

**Styling:** All fields use Bootstrap 5 form-control class

---

## Admin Panel

### RoomAdmin

- **List Display:** name, room_type, ac_type, price_per_night, is_available
- **List Filters:** room_type, ac_type, is_available
- **Search Fields:** name, description

### GalleryAdmin

- **List Display:** title, uploaded_at
- **Search Fields:** title, description

### ContactMessageAdmin

- **List Display:** name, email, phone, created_at
- **Search Fields:** name, email, message
- **Read-only Fields:** created_at

---

## Templates

### Template Hierarchy

```
base.html (Base template with navbar and footer)
├── home.html
├── about.html
├── services.html
├── rooms.html
├── gallery.html
└── contact.html
```

### Base Template Features (`base.html`)

- Responsive Bootstrap 5 navbar
- Hero section on home page
- Footer with social media links
- Font Awesome icons
- AOS animation library
- Google Fonts integration
- Custom CSS and JS includes

### Page-Specific Templates

| Template | Features |
|----------|----------|
| `home.html` | Hero section, featured rooms, gallery preview |
| `about.html` | Owner info, story, facilities |
| `services.html` | Service listings |
| `rooms.html` | Room cards with filtering sidebar |
| `gallery.html` | Lightbox image gallery |
| `contact.html` | Contact form, Google Maps, WhatsApp link |

---

## Static Files

### CSS (`guesthouse/static/guesthouse/css/styles.css`)

Features:
- Bootstrap 5 integration
- Custom CSS variables
- Glassmorphism effects
- Responsive design
- Navbar overlap fix (padding-top: 80px)
- AOS animation styles
- Custom button styles
- Card styling
- Gallery lightbox styles

### JavaScript (`guesthouse/static/guesthouse/js/scripts.js`)

Features:
- AOS animation initialization
- Navbar scroll effect
- Lightbox functionality for gallery
- Smooth scrolling
- Form validation feedback

---

## Custom Template Tags

### Custom Filters (`guesthouse/templatetags/custom_filters.py`)

**mul Filter:**
- Multiplies two values
- Usage: `{{ value|mul:arg }}`
- Returns: Integer result of multiplication
- Error handling: Returns 0 on invalid input

---

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Navigate to project directory:**
   
```
bash
   cd /path/to/kingsukh_guesthouse
   
```

2. **Create virtual environment:**
   
```
bash
   python -m venv venv
   
```

3. **Activate virtual environment:**
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install dependencies:**
   
```
bash
   pip install -r requirements.txt
   
```

5. **Run migrations:**
   
```
bash
   python manage.py makemigrations
   python manage.py migrate
   
```

6. **Create superuser:**
   
```
bash
   python manage.py createsuperuser
   
```

7. **Collect static files:**
   
```
bash
   python manage.py collectstatic
   
```

8. **Run development server:**
   
```
bash
   python manage.py runserver
   
```

9. **Access the site:**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

---

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```
env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Key Settings (`kingsukh_guesthouse/settings.py`)

| Setting | Value | Description |
|---------|-------|-------------|
| `SECRET_KEY` | Environment variable | Django secret key |
| `DEBUG` | True/False | Debug mode |
| `ALLOWED_HOSTS` | List | Allowed hostnames |
| `DATABASE` | SQLite | Database engine |
| `STATIC_URL` | `/static/` | Static files URL |
| `MEDIA_URL` | `/media/` | Media files URL |

### Media & Static Files

- **Static Files:** Stored in `guesthouse/static/guesthouse/`
- **Media Files:** Stored in `media/` directory
  - Room images: `media/rooms/`
  - Gallery images: `media/gallery/`

---

## Usage Guide

### Managing Rooms

1. Navigate to Admin panel (`/admin/`)
2. Login with superuser credentials
3. Go to "Rooms" section
4. Click "Add" to add a new room
5. Fill in room details:
   - Name
   - Description
   - Price per night
   - Room type (Standard/Deluxe)
   - AC type (AC/Non-AC)
   - Amenities (comma-separated)
   - Upload room image
   - Set availability
6. Save the room

### Managing Gallery

1. Go to Admin panel → "Gallery Images"
2. Click "Add" to upload new image
3. Fill in:
   - Title (optional)
   - Image file
   - Description (optional)
4. Save

### Viewing Contact Messages

1. Go to Admin panel → "Contact Messages"
2. View all submitted messages
3. Messages are sorted by creation date (newest first)

### WhatsApp Booking

- Each room has a "Book Now" button
- Clicking redirects to WhatsApp with pre-filled message
- Room name is included in the message
- Default WhatsApp number: `91XXXXXXXXXX` (configurable in views.py)

---

## Deployment

### PythonAnywhere

1. Create PythonAnywhere account
2. Upload project files
3. Set up virtual environment
4. Configure static files:
   
```
python
   # In WSGI configuration
   STATIC_ROOT = '/home/username/staticfiles'
   
```
5. Configure media files:
   
```
python
   MEDIA_ROOT = '/home/username/media'
   
```
6. Run migrations
7. Configure web app in PythonAnywhere dashboard

### Render

1. Connect GitHub repository
2. Configure environment variables:
   - `SECRET_KEY`
   - `DEBUG=False`
3. Build command: `pip install -r requirements.txt`
4. Start command: `python manage.py migrate && gunicorn kingsukh_guesthouse.wsgi`
5. Deploy

### Heroku

1. Create Heroku app
2. Add to `requirements.txt`:
   
```
   gunicorn
   whitenoise
   dj-database-url
   
```
3. Configure `settings.py` for WhiteNoise
4. Add `Procfile`:
   
```
   web: gunicorn kingsukh_guesthouse.wsgi
   
```
5. Deploy via Git

---

## Customization

### Changing Colors

Edit CSS variables in `guesthouse/static/guesthouse/css/styles.css`:

```
css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
    --accent-color: #your-color;
}
```

### Changing Fonts

Update Google Fonts link in `base.html`:

```
html
<link href="https://fonts.googleapis.com/css2?family=YourFont:wght@400;700&display=swap" rel="stylesheet">
```

### WhatsApp Number

Update in `guesthouse/views.py`:

```
python
base_url = "https://wa.me/91YOURNUMBER?text=..."
```

### Address & Contact Info

Update in `guesthouse/templates/guesthouse/contact.html`

### Adding New Pages

1. Create view function in `views.py`
2. Add URL pattern in `urls.py`
3. Create template in `templates/guesthouse/`
4. Add navbar link in `base.html`

---

## Security Recommendations

1. **Change SECRET_KEY** - Generate a new key for production
2. **Set DEBUG=False** - Disable debug mode in production
3. **Use HTTPS** - Enable SSL/TLS
4. **Update ALLOWED_HOSTS** - Specify exact domain names
5. **Secure Media Files** - Configure proper file permissions
6. **Regular Updates** - Keep dependencies updated

---

## Support

For issues or questions:
- Check Django documentation: https://docs.djangoproject.com/
- Check Bootstrap documentation: https://getbootstrap.com/docs/
- Review existing issues in the repository

---
