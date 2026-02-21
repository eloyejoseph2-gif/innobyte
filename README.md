# Kingsukh Guest House

A modern, responsive website for Kingsukh Guest House built with Django.

## Features

- **Home Page**: Hero section, featured rooms, services, testimonials
- **About Page**: Owner introduction, story, facilities
- **Services Page**: Detailed service offerings
- **Rooms Page**: Dynamic room listings with filtering
- **Gallery Page**: Image gallery with lightbox
- **Contact Page**: Contact form, Google Maps integration
- **WhatsApp Booking**: Direct booking integration
- **Admin Panel**: Full Django admin for content management
- **Responsive Design**: Mobile-first approach with Bootstrap 5
- **Modern UI**: Glassmorphism, animations, smooth scrolling

## Tech Stack

- **Backend**: Django 5.1.1
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Styling**: Bootstrap 5, Custom CSS, Google Fonts
- **Icons**: Font Awesome
- **Animations**: AOS (Animate On Scroll)

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory.

2. **Create a virtual environment**:
   ```
   python -m venv kingsukh_env
   ```

3. **Activate the virtual environment**:
   - On Windows: `kingsukh_env\Scripts\activate`
   - On macOS/Linux: `source kingsukh_env/bin/activate`

4. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

5. **Run migrations**:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser**:
   ```
   python manage.py createsuperuser
   ```
   Follow the prompts to create an admin user.

7. **Run the development server**:
   ```
   python manage.py runserver
   ```

8. **Access the website**:
   - Main site: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Configuration

### Environment Variables

Create a `.env` file in the project root for sensitive settings:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### Media Files

Room and gallery images are stored in the `media/` directory.

### Static Files

CSS, JS, and static images are in `guesthouse/static/guesthouse/`.

## Deployment

### PythonAnywhere

1. Create a PythonAnywhere account
2. Upload your code
3. Set up a virtual environment
4. Configure static files and media files
5. Set environment variables
6. Run migrations
7. Configure web app settings

### Render

1. Connect your GitHub repository
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `python manage.py migrate && python manage.py runserver 0.0.0.0:$PORT`
4. Configure environment variables
5. Deploy

## Usage

### Adding Rooms

1. Go to Admin panel (`/admin/`)
2. Add rooms under "Rooms" section
3. Upload room images
4. Set prices and amenities

### Managing Gallery

1. Upload images via Admin panel
2. Add titles and descriptions

### Contact Messages

All contact form submissions are stored in the database and can be viewed in the Admin panel.

## Customization

- **Colors**: Modify CSS variables in `styles.css`
- **Fonts**: Update Google Fonts links in `base.html`
- **WhatsApp Number**: Change in `views.py` and contact page
- **Address**: Update in `contact.html`

## Security Notes

- Change `SECRET_KEY` in production
- Set `DEBUG=False` in production
- Use HTTPS in production
- Regularly update dependencies

## License

This project is for educational/commercial use. Please respect the licensing of third-party libraries used.

## Support

For issues or questions, please check the Django documentation or create an issue in the repository.
