# FSP - Full Service Provider

A Django-based e-commerce platform for solar panels, inverters, and batteries with an integrated AI chatbot for customer support.

## Project Overview

FSP is a comprehensive e-commerce solution built with Django that specializes in renewable energy products. The platform features product management, shopping cart functionality, order processing, and an intelligent chatbot for customer assistance.

## Features

### Core Functionality
- **Product Catalog**: Browse and manage solar panels, inverters, and batteries
- **Shopping Cart**: Add products to cart and manage quantities
- **Order Management**: Complete order processing system
- **User Authentication**: Secure login and signup functionality
- **Admin Panel**: Comprehensive admin interface for product and order management
- **Contact System**: Customer message handling through contact forms

### AI Integration
- **Chatbot**: Intelligent customer support chatbot (`chatbot.py`)
- Automated customer assistance
- Product inquiries and support

### User Interface
- **Responsive Design**: Mobile-friendly interface
- **Theme Toggle**: Light/dark mode support
- **Dynamic Pages**:
  - Home page
  - Product categories (Batteries, Inverters, Solar Panels)
  - Services page
  - Admin panel
  - Authentication pages

## Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite3
- **Frontend**: HTML, CSS, JavaScript
- **Static Assets**: CSS modules, JavaScript components

## Project Structure

```
fsp/
├── chatbot.py              # AI chatbot implementation
├── test_chatbot.py         # Chatbot tests
├── manage.py               # Django management script
├── db.sqlite3              # SQLite database
├── fsp/                    # Main project directory
│   ├── settings.py         # Project settings
│   ├── urls.py             # URL routing
│   ├── views.py            # Main views
│   └── wsgi.py             # WSGI configuration
├── store/                  # Store application
│   ├── models.py           # Data models
│   ├── views.py            # Store views
│   ├── admin.py            # Admin configuration
│   ├── context_processors.py
│   └── migrations/         # Database migrations
├── static/fsp/             # Static files
│   ├── css/                # Stylesheets
│   └── js/                 # JavaScript files
├── templates/              # HTML templates
└── media/products/         # Product images
```

## Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository** (if applicable)
   ```bash
   cd D:\Django\Django\fsp
   ```

2. **Activate virtual environment**
   ```powershell
   & D:\Django\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main site: `http://localhost:8000/`
   - Admin panel: `http://localhost:8000/admin/`

## Models

### Product
- Product information (name, description, price, brand)
- Product images
- Category management

### CartItem
- User cart management
- Product quantities
- Cart total calculations

### Order
- Order processing
- Order history
- Quantity tracking

### ContactMessage
- Customer inquiries
- Message management

## Static Assets

### CSS Modules
- `layout.css` - Main layout styles
- `navbar.css` - Navigation bar
- `footer.css` - Footer styles
- `home.css` - Homepage styles
- `shop-common.css` - Common shop styles
- `chatbot.css` - Chatbot interface
- `admin-panel.css` - Admin interface
- `auth.css` - Authentication pages
- `services.css` - Services page
- `edit-product.css` - Product editing

### JavaScript Components
- `theme-toggle.js` - Light/dark mode
- `chatbot.js` - Chatbot functionality
- `shop-common.js` - Shopping features
- `admin-panel.js` - Admin operations
- `auth.js` - Authentication
- `home.js` - Homepage interactions
- `services.js` - Services functionality
- `contact-form.js` - Contact form handling
- `edit-product.js` - Product editing

## Development

### Running Tests
```bash
python manage.py test
python test_chatbot.py
```

### Database Management
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Access database shell
python manage.py dbshell
```

### Admin Panel
Access the admin panel at `/admin/` to manage:
- Products
- Orders
- Users
- Contact messages

## Configuration

Key settings are located in `fsp/settings.py`:
- Database configuration
- Static files settings
- Media files settings
- Installed apps
- Middleware configuration

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

[Add your license information here]

## Contact

For support or inquiries, use the contact form on the website or reach out through the chatbot feature.

## Roadmap

- [ ] Payment gateway integration
- [ ] Enhanced chatbot capabilities
- [ ] Product reviews and ratings
- [ ] Email notifications
- [ ] Advanced search functionality
- [ ] Multi-language support
- [ ] API development

---

**Version**: 1.0  
**Last Updated**: December 2025
