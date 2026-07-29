# EcoMotion 🌱

A gamified environmental sustainability platform built with Django that encourages eco-friendly behaviors through interactive games, challenges, and rewards.

## 🌟 Features

### 🎮 Interactive Games
- **Carbon Footprint Game**: Make eco-friendly choices and learn about carbon savings
- **Eco Shopping Challenge**: Practice sustainable shopping decisions
- Real-time scoring system with environmental impact tracking

### 📊 Dashboard & Analytics
- Personal eco-impact dashboard with progress tracking
- Weekly carbon footprint visualization
- Streak tracking for consistent eco-actions
- Points and achievements system

### 🏆 Gamification Elements
- Earn eco-points for sustainable choices
- Achievement badges and streaks
- Ethereum rewards integration (MetaMask support)
- Leaderboards and challenges

### 🔐 User Management
- Custom user authentication system
- User profiles with points tracking
- Secure login/logout functionality

### 🌍 Environmental Modules
- **AirGuard**: Air quality monitoring and improvement
- **ForestGuard**: Forest conservation activities
- **Water Conservation**: Water-saving action tracking

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Django 5.1.1
- SQLite (default database)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Ecomotion
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   pip install PyJWT  # For authentication tokens
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and go to `http://127.0.0.1:8000/`

## 📁 Project Structure

```
EcoMotion/
├── EcoMotion/              # Main project settings
│   ├── settings.py         # Django configuration
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── home/                   # Main application
│   ├── models.py          # CustomUser model
│   ├── views.py           # Game logic and views
│   ├── urls.py            # App URL patterns
│   ├── manager.py         # Custom user manager
│   └── static/data/       # Game data files
│       ├── carbon_questions.txt
│       ├── shopping_items.txt
│       ├── eco_facts.txt
│       └── facts.txt
├── templates/             # HTML templates
│   ├── index.html         # Dashboard
│   ├── carbon_game.html   # Carbon footprint game
│   ├── eco_shopping.html  # Shopping challenge
│   ├── game_result.html   # Game results
│   └── ...
├── static/               # Static files
│   └── img/             # Images
└── manage.py            # Django management script
```

## 🎯 Game Mechanics

### Carbon Footprint Game
- **Questions**: 30 different scenarios covering transport, food, energy, and lifestyle choices
- **Scoring**: 10 points per correct eco-friendly choice
- **Impact Tracking**: Real carbon savings calculated (0.05kg to 3.0kg CO2)
- **Rounds**: 3 random questions per game session

### Eco Shopping Challenge
- **Scenarios**: Sustainable shopping decisions
- **Impact**: Packaging waste reduction tracking
- **Rewards**: Points for eco-friendly choices
- **Education**: Environmental facts after each game

## 🔧 Configuration

### Environment Variables
The project uses Django's default settings. For production, consider:
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use environment variables for sensitive data
- Set up proper database (PostgreSQL recommended)

### Database
- **Development**: SQLite (included)
- **Custom User Model**: `home.CustomUser`
- **Fields**: username, email, points, created_at

## 🎨 Frontend Features

### Dashboard Components
- **Eco Impact Tracker**: Daily and monthly progress
- **Interactive Charts**: Weekly carbon footprint visualization
- **Action Cards**: Soil, Water, and Challenge modules
- **MetaMask Integration**: Ethereum rewards connection

### Responsive Design
- Mobile-friendly interface
- Modern CSS with animations
- Progress bars and interactive elements
- Real-time notifications

## 🔗 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Dashboard home page |
| `/login_view/` | GET/POST | User authentication |
| `/carbon_footprint_game/` | GET/POST | Carbon game interface |
| `/eco_shopping_game/` | GET/POST | Shopping challenge |
| `/profile/` | GET | User profile page |
| `/airguard/` | GET | Air quality module |
| `/forestguard/` | GET | Forest conservation |

## 🌐 Integration Features

### External Project Connection
- JWT token-based authentication for connecting to other projects
- Shared secret key system for secure communication
- Redirect functionality to external platforms

### MetaMask Integration
- Web3 wallet connection
- Ethereum reward system
- Blockchain-based achievement tracking

## 🧪 Testing

Run tests using Django's testing framework:
```bash
python manage.py test
```

Test files are located in `home/tests.py`.

## 📈 Performance & Scalability

### Current Setup
- SQLite database (suitable for development)
- Session-based game state management
- File-based data storage for game content

### Production Recommendations
- Migrate to PostgreSQL/MySQL
- Implement Redis for session management
- Add caching for game data
- Set up proper logging

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Game Data Format

### Carbon Questions (`carbon_questions.txt`)
```
Question text|field_name|option1_value,option1_label|option2_value,option2_label|correct_answer
```

### Shopping Items (`shopping_items.txt`)
```
Item description|field_name|option1_value,option1_label|option2_value,option2_label|eco_choice
```

## 🔒 Security Features

- CSRF protection enabled
- Custom user authentication
- Password validation
- Secure session management
- JWT token authentication for external integrations

## 🌱 Environmental Impact

The platform tracks and gamifies:
- **Carbon Footprint Reduction**: Up to 3kg CO2 savings per game
- **Packaging Waste Reduction**: 0.05kg to 0.4kg per eco-choice
- **Sustainable Behavior Adoption**: Through engaging gameplay
- **Environmental Education**: Facts and tips integration

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the documentation in the code comments
- Review the game data files for content structure

## 🎉 Acknowledgments

- Built with Django 5.1.1
- Environmental data sourced from sustainability research
- Game mechanics inspired by behavioral psychology
- UI/UX designed for maximum engagement

---

**Start your eco-journey today! 🌍✨**