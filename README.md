# Airtel Sim Card App

A modern, beautiful Django web application for Airtel SIM card management with stunning UI design.

## Features

- 🎨 **Modern Design**: Beautiful gradient backgrounds, glassmorphism effects, and smooth animations
- 🔐 **Password Management**: Change PIN with validation
- 💰 **Balance Checking**: Secure balance check with password verification and attempt limiting
- 💳 **Loan Services**: Check loan eligibility
- 📱 **Responsive**: Works on all devices
- 🎯 **User-Friendly**: Intuitive navigation and clear messaging

## Screenshots

The app features:
- Animated gradient backgrounds
- Glassmorphism UI elements
- Font Awesome icons
- Hover effects and transitions
- Professional color schemes

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Git (optional, for cloning)

### Installation

1. **Download the project**
   - Clone: `git clone <repository-url>`
   - Or download the ZIP file and extract it

2. **Navigate to project directory**
   ```bash
   cd AirtelSimCard
   ```

3. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open in browser**
   - Go to: http://127.0.0.1:8000/

## Default Credentials

- **Default PIN**: `1234`
- Change it using the "Change Password" option

## Usage

1. **Home Page**: Welcome screen with app features
2. **Room**: Main menu with options
3. **Change Password**: Update your PIN (requires current PIN)
4. **Check Balance**: View account balance (requires PIN, 4 attempts max)
5. **Get a Loan**: Check loan eligibility

## Project Structure

```
Airtelsimcard/
├── Airtelsimcard/          # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── sim/                     # Main app
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       ├── home.html
│       ├── room.html
│       ├── change_password.html
│       ├── check_balance.html
│       └── get_loan.html
├── requirements.txt
├── README.md
└── manage.py
```

## Technologies Used

- **Backend**: Django 5.2.4
- **Frontend**: HTML5, CSS3, JavaScript
- **Icons**: Font Awesome 6
- **Styling**: Custom CSS with modern effects

## Features Details

### Security
- PIN-based authentication
- Attempt limiting (4 tries for balance check)
- Account locking after failed attempts

### Design
- Animated gradients
- Glassmorphism effects
- Responsive grid layouts
- Smooth transitions

## Contributing

Feel free to fork and contribute to this project!

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please open an issue in the repository.