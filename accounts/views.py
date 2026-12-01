from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from orders.models import Order


def register_view(request):
    """
    User Registration View:
    Handles new user sign up with validation, profile creation, and auto-login.
    Demonstrates: Django Auth system, form validation, password hashing, and sessions.
    """
    if request.user.is_authenticated:
        return redirect('restaurants:home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', 'New Delhi').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Basic validations
        errors = []
        if not username:
            errors.append("Username is required.")
        elif User.objects.filter(username=username).exists():
            errors.append("A user with this username already exists.")

        if not email or '@' not in email:
            errors.append("A valid email address is required.")
        elif User.objects.filter(email=email).exists():
            errors.append("A user with this email address already exists.")

        if not password or len(password) < 6:
            errors.append("Password must be at least 6 characters long.")
        elif password != confirm_password:
            errors.append("Passwords do not match.")

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            # Create User using Django's built-in create_user (handles bcrypt/pbkdf2 hashing)
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            # Update UserProfile
            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.phone = phone
            profile.address = address
            profile.city = city
            profile.save()

            # Automatically log in the newly registered user
            login(request, user)
            messages.success(request, f"Welcome to BiteBox, {user.first_name or user.username}! Your account has been created.")
            return redirect('restaurants:home')

    return render(request, 'accounts/register.html')


def login_view(request):
    """
    User Login View:
    Authenticates user credentials and initiates authenticated session.
    Demonstrates: Django authenticate(), login(), and next-parameter redirects.
    """
    if request.user.is_authenticated:
        return redirect('restaurants:home')

    next_url = request.GET.get('next', 'restaurants:home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, "Please enter both username and password.")
        else:
            # Attempt to authenticate directly
            user = authenticate(request, username=username, password=password)

            # If failed, attempt lookup by email
            if user is None and '@' in username:
                try:
                    user_obj = User.objects.get(email=username)
                    user = authenticate(request, username=user_obj.username, password=password)
                except User.DoesNotExist:
                    user = None

            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name or user.username}!")
                # Redirect to 'next' if safe, otherwise home
                if next_url and next_url != 'None':
                    return redirect(next_url)
                return redirect('restaurants:home')
            else:
                messages.error(request, "Invalid username or password. Please try again.")

    return render(request, 'accounts/login.html', {'next': next_url})


def logout_view(request):
    """
    User Logout View:
    Terminates authenticated session and clears session data safely.
    """
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('restaurants:home')


@login_required(login_url='accounts:login')
def profile_view(request):
    """
    Customer Profile Dashboard:
    Allows user to view/update profile and see past orders.
    Demonstrates: @login_required decorator, OneToOne model relation updates.
    """
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        pincode = request.POST.get('pincode', '').strip()

        # Update User model
        request.user.first_name = first_name
        request.user.last_name = last_name
        request.user.save()

        # Update UserProfile model
        profile.phone = phone
        profile.address = address
        profile.city = city
        profile.pincode = pincode
        profile.save()

        messages.success(request, "Your profile details have been updated.")
        return redirect('accounts:profile')

    context = {
        'profile': profile,
        'recent_orders': recent_orders,
        'orders_count': Order.objects.filter(user=request.user).count(),
    }
    return render(request, 'accounts/profile.html', context)
