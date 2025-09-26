from django.shortcuts import render,redirect,HttpResponse,get_object_or_404
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import User
from exercises.models import Exercise
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from datetime import date
from .forms import UserProfileForm
from decimal import Decimal, InvalidOperation
import os
import sys
from django.urls import reverse

from .api import get_musculation_response




def home(request):
    if not request.user.is_authenticated:
        return render(request, 'index.html')

    if request.method == 'POST':
        message = request.POST.get('message')
        response =  get_musculation_response(message)


        return JsonResponse({'message':message, 'response':response})



    return render(request, 'home.html')

def signUp(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        date_of_birth = request.POST.get('date_of_birth')
        weight = request.POST.get('weight')
        height = request.POST.get('height')
        goal_weight = request.POST.get('goal_weight')
        activity_level = request.POST.get('activity_level')
        sex = request.POST.get('sex')
        training_frequency = request.POST.get('training_frequency')
        hashed_password = make_password(password)

        if not (email and username and password and date_of_birth):
            return render(request, 'signUp.html', {'error_message': 'Email, username, and password are required.'})

        user = User (
            email = email,
            username = username,
            password=hashed_password,
            date_of_birth = date_of_birth,
            weight = weight,
            height = height,
            goal_weight = goal_weight,
            activity_level = activity_level,
            sex = sex,
            training_frequency = training_frequency,
        )
        user.save()
        return redirect('home')


    return render(request, 'signUp.html',)

def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username_or_email')
        password = request.POST.get('password')

        user = authenticate(request, username=username_or_email, password=password)
        if not user:
            try:
                user = User.objects.get(email=username_or_email)
                user = authenticate(request, username=user.username, password=password)
            except User.DoesNotExist:
                pass

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error_message = "Invalid username/email or password."
            return render(request, 'login.html', {'error_message': error_message})

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')



@login_required
def profile(request):
    user = request.user
    return render(request, 'profile.html', {'user': user})

@login_required
def edit_profile(request):
    user = request.user
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('profile')  # Redirect to the profile page after successful update
    else:
        form = UserProfileForm(instance=user)

    return render(request, 'edit_profile.html', {'form': form})
@login_required
def dashboard(request):
    if not request.user.is_authenticated:
        return HttpResponse("You need to login to access the dashboard.")

    try:
        user = get_object_or_404(User, username=request.user.username)
        weight = Decimal(user.weight)
        height = Decimal(user.height)
        goal_weight = Decimal(user.goal_weight)

        today = date.today()
        age = today.year - user.date_of_birth.year - (
                    (today.month, today.day) < (user.date_of_birth.month, user.date_of_birth.day))

        bmr = calculate_bmr(user.sex, weight, height, age)
        calories = calculate_daily_calories(bmr, user.activity_level)
        goal_calories = calculate_goal_calories(calories,goal_weight,weight)
        protein = calculate_protein(weight)
        fat = calculate_fat(goal_calories)
        carbs = calculate_carbs(goal_calories, protein, fat)

        # Round values for display if necessary
        weight = round(weight, 2)
        height = round(height, 2)
        goal_weight = round(goal_weight, 2)
        calories = round(calories, 2)
        protein = round(protein, 2)
        fat = round(fat, 2)
        carbs = round(carbs, 2)
        weekly_plan = user.weekly_plan if user.weekly_plan else None

        # Prepare exercises for each day based on the weekly plan
        exercises_by_day = {}
        if weekly_plan:
            for day, muscle_group in weekly_plan.items():
                if muscle_group != 'Rest':
                    # Fetch 5 random exercises for the specified muscle group
                    exercises = Exercise.objects.filter(target_muscle=muscle_group).order_by('?')[:5]
                    exercises_by_day[day] = exercises
                else:
                    exercises_by_day[day] = []

        return render(request, 'dashboard.html', {
            'weight': weight,
            'height': height,
            'goal_weight': goal_weight,
            'calories': calories,
            'goal_calories': goal_calories,
            'protein': protein,
            'carbs': carbs,
            'fat': fat,
            'weekly_plan': weekly_plan,
            'exercises_by_day': exercises_by_day
        })

    except (InvalidOperation, AttributeError, ValueError) as e:
        return HttpResponse(f"An error occurred: {str(e)}")

def calculate_bmr(gender, weight, height, age):
    if gender in ["female", "F", "f", "Female"]:
        women = (weight * Decimal('10')) + (height * Decimal('6.25')) - (age * Decimal('5')) - Decimal('161')
        return int(women)
    else:
        men = (weight * Decimal('10')) + (height * Decimal('6.25')) - (age * Decimal('5')) + Decimal('5')
        return int(men)


def calculate_daily_calories(bmr, activity_level):
    activity_factors = {
        "NVA": Decimal('1.2'),
        "LA": Decimal('1.375'),
        "A": Decimal('1.55'),
        "VA": Decimal('1.725')
    }

    if activity_level in activity_factors:
        calories = bmr * activity_factors[activity_level]
    else:
        calories = bmr * Decimal('1.2')  # Default to sedentary activity level

    return calories

def calculate_goal_calories(calories,goal_weight,weight):
    if weight < goal_weight:
        goal_calories = calories+500
        return goal_calories
    elif weight > goal_weight:
        goal_calories = calories - 500
        return goal_calories
    else:
        return calories





def calculate_protein(weight):
   return weight * Decimal('2.0')


def calculate_fat(goal_calories):
    fat = (goal_calories * Decimal('0.25')/Decimal('9'))
    return fat


def calculate_carbs(goal_calories, protein, fat):
    carbs = (goal_calories - (protein*Decimal('4'))-fat*Decimal('9'))/Decimal('4')
    return carbs


@login_required
def update_weekly_plan(request):
    MUSCLE_GROUP_CHOICES = [
        ('chest', 'Chest'),
        ('back', 'Back'),
        ('legs', 'Legs'),
        ('abs', 'Abs'),
        ('shoulders', 'Shoulders'),
        ('arms', 'Arms'),
        ('rest', 'Rest')
    ]

    if request.method == 'POST':
        weekly_plan = {
            'Monday': request.POST.get('monday'),
            'Tuesday': request.POST.get('tuesday'),
            'Wednesday': request.POST.get('wednesday'),
            'Thursday': request.POST.get('thursday'),
            'Friday': request.POST.get('friday'),
            'Saturday': request.POST.get('saturday'),
            'Sunday': request.POST.get('sunday')
        }
        request.user.weekly_plan = weekly_plan
        request.user.save()
        return redirect('dashboard')

    return render(request, 'update_weekly_plan.html', {'MUSCLE_GROUP_CHOICES': MUSCLE_GROUP_CHOICES})

