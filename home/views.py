from django.shortcuts import render,redirect
from home.models import CustomUser
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
import os, random
from django.contrib.auth.decorators import login_required
from EcoMotion import settings
import jwt
# Create your views here.

import jwt
import time
from django.shortcuts import redirect

# Add this to your views.py file
# A shared secret key - must be identical in both projects
SHARED_AUTH_SECRET = "ecomotion_unibuddy_shared_secret_key"

def redirect_to_second_project(request, path='/'):
    """Redirect to the second project with authentication token"""
    if request.user.is_authenticated:
        # Create a JWT token with user information
        payload = {
            'email': request.user.email,
            'username': request.user.username,
            'exp': int(time.time() + 300)  # 5 minute expiration
        }
        
        token = jwt.encode(payload, SHARED_AUTH_SECRET, algorithm='HS256')
        
        # Redirect to the token-login endpoint in the second project
        redirect_url = f"http://192.168.151.30:8088/token-login/?token={token}&next={path}"
        return redirect(redirect_url)
    else:
        # If not authenticated, redirect to login page of second project
        return redirect("http://192.168.151.30:8088/login")

def index(request):
    return render(request,'index.html')
def forestguard(request):
    return render(request,'forestguard.html')
def login_view(request):
    if request.user.is_authenticated:
        return redirect("/")
    if request.method=="POST":
        # Handle Signup
        if "username" in request.POST :
            username = request.POST.get('username')
            email = request.POST.get('signup_email')
            password = request.POST.get('signup_p')

            if not username or not email or not password:
                messages.warning(request, "Enter all fields!")
                return redirect('/login_view')

            if CustomUser.objects.filter(username=username).exists():
                messages.warning(request, "Username already exists, try a new one!")
                return redirect('/login_view')

            user = CustomUser(username=username, email=email)
            user.set_password(password)  # Hash the password
            user.save()
            messages.success(request, "Account created successfully! Please log in.")
            login(request, user)
            return redirect('/')
        # Handle Login
        else:
            email = request.POST.get('email')
            password = request.POST.get('password')

            if not email or not password:
                messages.warning(request, "Oops! Looks like some fields are missing. Try again.")
                return render(request, 'login.html')

            user = authenticate(request, email=email, password=password)  # Pass request to authenticate
            if user is not None:
                login(request, user)
                return redirect('/')
            else:
                messages.error(request, "Bad Credentials!")
                return render(request, 'login.html')

    return render(request, "login.html")
def show_score(request):
    sc = round(random.uniform(1.0, 5.0), 1)  # Random float from 1.0 to 5.0
    return render(request, 'index.html', {'sc': sc})
def logout_view(request):
    logout(request)
    return redirect('/')
def carbon(request):
    return render(request,"carbon.html")
def game(request):
    return render(request,"game.html")
def airguard(request):
    return render(request,"airguard.html")
QUESTION_FILE_PATH = os.path.join(settings.BASE_DIR, 'home/static/data/carbon_questions.txt')
FACTS_FILE = os.path.join(settings.BASE_DIR, 'home/static/data/facts.txt')
def load_questions():
    with open(QUESTION_FILE_PATH, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    questions = []
    for line in lines:
        q, name, opt1, opt2, correct = line.strip().split('|')
        val1, lbl1 = opt1.split(',')
        val2, lbl2 = opt2.split(',')
        questions.append({
            'question': q,
            'name': name,
            'options': [(val1, lbl1), (val2, lbl2)],
            'correct': correct
        })
    return questions

@login_required
@login_required
def carbon_footprint_game(request):
    if 'game_questions' not in request.session:
        all_questions = load_questions()
        selected = random.sample(all_questions, 3)
        request.session['game_questions'] = selected
        request.session['current_round'] = 0
        request.session['score'] = 0
        request.session['carbon_saved'] = 0.0  # Initialize carbon saved

    questions = request.session['game_questions']
    round_index = request.session['current_round']

    if round_index >= len(questions):
        score = request.session['score']
        carbon_saved = request.session['carbon_saved']
        user = request.user
        user.points += score
        user.save()

        # Clear game session
        del request.session['game_questions']
        del request.session['current_round']
        del request.session['score']
        del request.session['carbon_saved']  # Clear carbon_saved session data

        return render(request, 'game_result.html', {'score': score, 'carbon_saved': carbon_saved, 'points': user.points})

    current = questions[round_index]

    if request.method == 'POST':
        answer = request.POST.get(current['name'])
        if answer == current['correct']:
            # Add score and carbon saved for the correct answer
            request.session['score'] += 10
            carbon_key = f"{current['name']}_{answer}"
            if CARBON_SAVINGS.get(carbon_key):
                request.session['carbon_saved'] += CARBON_SAVINGS[carbon_key]

        request.session['current_round'] += 1
        return redirect('carbon_footprint_game')

    return render(request, 'carbon_game.html', {
        'round': current,
        'round_number': round_index + 1,
        'total_rounds': len(questions),
        'game_active': True
    })


CARBON_SAVINGS = {
    "transport_bike": 2.0,
    "food_veg": 1.5,
    "cooling_fan": 1.0,
    "commute_public": 1.8,
    "drink_refill": 0.2,
    "light_led": 0.3,
    "bag_cloth": 0.1,
    "dishes_basin": 0.4,
    "shower_short": 0.8,
    "charging_timed": 0.2,
    "thermo_low": 1.2,
    "laundry_cold": 0.6,
    "drying_line": 1.0,
    "petfood_plant": 1.5,
    "energy_solar": 2.5,
    "habit_carpool": 1.2,
    "vacation_train": 3.0,
    "paper_double": 0.1,
    "printer_digital": 0.2,
    "grocery_bulk": 0.4,
    "brush_bamboo": 0.05,
    "foodwaste_compost": 0.6,
    "clothes_reuse": 1.0,
    "furniture_reused": 1.2,
    "lunch_tiffin": 0.3,
    "street_walk": 1.0,
    "beverage_mug": 0.3,
    "napkin_cloth": 0.1,
    "homecool_open": 0.7,
    "veggies_basket": 0.2
}

def load_facts():
    with open(FACTS_FILE, encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]
@login_required
@login_required
def carbon_game_result(request):
    score = request.session.get('last_score', 0)
    carbon_saved = request.session.get('carbon_saved', 0.0)  # Get carbon saved from session
    fact = request.session.get('fact', "")
    points = request.user.profile.points if hasattr(request.user, 'profile') else 0

    return render(request, 'game_result.html', {
        'score': score,
        'carbon_saved': carbon_saved,  # Pass carbon_saved to the result page
        'fact': fact,
        'points': points,
        'game_active': True
    })


def profile(request):
    return render(request,"profile.html")
def reedem(request):
    return render(request,"reedem.html")
def recycle_rush(request):
    return render(request,"recycle_rush.html")



SHOPPING_ITEMS_PATH = os.path.join(settings.BASE_DIR, 'home/static/data/shopping_items.txt')
ECO_FACTS_FILE = os.path.join(settings.BASE_DIR, 'home/static/data/eco_facts.txt')

def load_shopping_items():
    """Load shopping items from file"""
    with open(SHOPPING_ITEMS_PATH, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    items = []
    for line in lines:
        try:
            parts = line.strip().split('|')
            if len(parts) < 5:
                continue  # Skip malformed lines
                
            item, name, opt1, opt2, eco_choice = parts
            
            # Handle options more carefully
            try:
                val1, lbl1 = opt1.split(',', 1)  # Split on first comma only
            except ValueError:
                val1, lbl1 = opt1, opt1  # Use the whole string as both value and label
                
            try:
                val2, lbl2 = opt2.split(',', 1)  # Split on first comma only
            except ValueError:
                val2, lbl2 = opt2, opt2  # Use the whole string as both value and label
                
            items.append({
                'item': item,
                'name': name,
                'options': [(val1, lbl1), (val2, lbl2)],
                'eco_choice': eco_choice
            })
        except Exception as e:
            print(f"Error processing line: {line.strip()}")
            print(f"Error details: {e}")
            # Continue processing other lines
            continue
    return items
# Environmental impact data (plastic/packaging saved in kg)
ECO_SHOPPING_IMPACT = {
    "produce_loose": 0.05,
    "produce_local": 0.3,
    "bag_reusable": 0.02,
    "bag_cloth": 0.03,
    "dairy_glass": 0.1,
    "dairy_bulk": 0.15,
    "grains_bulk": 0.2,
    "bread_local": 0.1,
    "cleaners_concentrated": 0.25,
    "cleaners_refill": 0.3,
    "toilet_recycled": 0.15,
    "toiletries_bar": 0.2,
    "snacks_bulk": 0.15,
    "beverages_concentrate": 0.4,
    "beverages_glass": 0.2,
    "pasta_cardboard": 0.05,
    "oil_glass": 0.1,
    "meat_butcher": 0.2,
    "frozen_bulk": 0.15,
    "condiments_glass": 0.1,
    "spices_refill": 0.05,
    "tea_loose": 0.03,
    "coffee_bulk": 0.1,
    "nuts_bulk": 0.15,
    "pet_bulk": 0.25,
    "household_durable": 0.3,
    "personal_refill": 0.15,
    "paper_recycled": 0.1,
    "laundry_concentrated": 0.2,
    "bath_plastic-free": 0.15
}

def load_eco_facts():
    """Load eco shopping facts from file"""
    with open(ECO_FACTS_FILE, encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

@login_required
def eco_shopping_game(request):
    """Main game function for the eco shopping challenge"""
    if 'shopping_game_items' not in request.session:
        all_items = load_shopping_items()
        selected = random.sample(all_items, 5)  # 5 shopping decisions per game
        request.session['shopping_game_items'] = selected
        request.session['current_item'] = 0
        request.session['shopping_score'] = 0
        request.session['packaging_saved'] = 0.0

    items = request.session['shopping_game_items']
    item_index = request.session['current_item']

    if item_index >= len(items):
        score = request.session['shopping_score']
        packaging_saved = request.session['packaging_saved']
        user = request.user
        user.points += score
        user.save()

        # Get a random eco fact to display
        facts = load_eco_facts()
        fact = random.choice(facts)

        # Clear game session
        del request.session['shopping_game_items']
        del request.session['current_item']
        del request.session['shopping_score']
        del request.session['packaging_saved']

        return render(request, 'shopping_result.html', {
            'score': score, 
            'packaging_saved': packaging_saved, 
            'points': user.points,
            'fact': fact
        })

    current = items[item_index]

    if request.method == 'POST':
        choice = request.POST.get(current['name'])
        if choice == current['eco_choice']:
            # Add score and packaging saved for the eco-friendly choice
            request.session['shopping_score'] += 10
            packaging_key = f"{current['name']}_{choice}"
            if ECO_SHOPPING_IMPACT.get(packaging_key):
                request.session['packaging_saved'] += ECO_SHOPPING_IMPACT[packaging_key]

        request.session['current_item'] += 1
        return redirect('eco_shopping_game')

    return render(request, 'eco_shopping.html', {
        'item': current,
        'item_number': item_index + 1,
        'total_items': len(items),
        'game_active': True
    })

@login_required
def shopping_game_result(request):
    """Display results of the eco shopping game"""
    score = request.session.get('shopping_score', 0)
    packaging_saved = request.session.get('packaging_saved', 0.0)
    fact = request.session.get('fact', "")
    points = request.user.points

    return render(request, 'shopping_result.html', {
        'score': score,
        'packaging_saved': packaging_saved,
        'fact': fact,
        'points': points,
        'game_active': True
    })