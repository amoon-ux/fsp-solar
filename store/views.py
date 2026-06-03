from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Product, CartItem, Order, ContactMessage
import json
import sys
import os

# Add parent directory to path to import chatbot module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from chatbot import get_gemini_response

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'signup.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})
            
        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {'error': 'Email already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('dynamic')

    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_panel')
            else:
                return redirect('dynamic')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('dynamic')

@login_required(login_url='login')
def admin_panel(request):
    if not request.user.is_staff:
        return redirect('dynamic')
        
    products = Product.objects.all().order_by('-created_at')
    orders = Order.objects.all().order_by('-created_at')
    contact_messages = ContactMessage.objects.all().order_by('-created_at')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        category = request.POST.get('category')
        
        if name and price and description and image and category:
            Product.objects.create(
                name=name,
                brand=brand,
                price=price,
                description=description,
                image=image,
                category=category
            )
            return redirect('admin_panel')
            
    return render(request, 'admin.html', {'products': products, 'orders': orders, 'contact_messages': contact_messages})

@login_required(login_url='login')
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        product.delete()
    return redirect('admin_panel')

@login_required(login_url='login')
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.brand = request.POST.get('brand')
        product.price = request.POST.get('price')
        product.description = request.POST.get('description')
        product.category = request.POST.get('category')
        
        if request.FILES.get('image'):
            product.image = request.FILES.get('image')
            
        product.save()
        return redirect('admin_panel')
        
    return render(request, 'edit_product.html', {'product': product})

def inverter_shop(request):
    products = Product.objects.filter(category='inverter').order_by('brand', '-created_at')
    return render(request, 'Inverter_shop.html', {'products': products})

def solar_shop(request):
    products = Product.objects.filter(category='solar').order_by('brand', '-created_at')
    return render(request, 'solarPanels_shop.html', {'products': products})

def battery_shop(request):
    products = Product.objects.filter(category='battery').order_by('brand', '-created_at')
    return render(request, 'battery_shop.html', {'products': products})

@login_required(login_url='login')
@login_required(login_url='login')
@require_POST
def add_to_cart(request, product_id):
    try:
        data = json.loads(request.body)
        quantity = int(data.get('quantity', 1))
    except:
        quantity = 1
    
    if quantity < 1:
        quantity = 1
    
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    else:
        cart_item.quantity = quantity
        cart_item.save()
    
    cart_count = CartItem.objects.filter(user=request.user).count()
    return JsonResponse({'status': 'success', 'cart_count': cart_count})

@login_required(login_url='login')
def get_cart_items(request):
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    items_data = []
    total_price = 0
    
    for item in cart_items:
        items_data.append({
            'id': item.id,
            'product_name': item.product.name,
            'product_price': str(item.product.price),
            'quantity': item.quantity,
            'image_url': item.product.image.url if item.product.image else '/static/fsp/logo.png',
            'total': str(item.product.price * item.quantity)
        })
        total_price += item.product.price * item.quantity
        
    return JsonResponse({'items': items_data, 'total_price': str(total_price)})

@login_required(login_url='login')
@require_POST
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    item.delete()
    cart_count = CartItem.objects.filter(user=request.user).count()
    return JsonResponse({'status': 'success', 'cart_count': cart_count})

@login_required(login_url='login')
@require_POST
def place_order(request):
    product_id = request.POST.get('product_id')
    
    full_name = request.POST.get('full_name')
    phone_number = request.POST.get('phone_number')
    email = request.POST.get('email')
    address = request.POST.get('address')
    
    if not (full_name and phone_number and email and address):
        return JsonResponse({'status': 'error', 'message': 'All fields are required.'}, status=400)

    if product_id:
        # Single product order
        product = get_object_or_404(Product, id=product_id)
        Order.objects.create(
            user=request.user,
            product=product,
            full_name=full_name,
            phone_number=phone_number,
            email=email,
            address=address
        )
    else:
        # Cart order
        cart_items = CartItem.objects.filter(user=request.user)
        if not cart_items.exists():
             return JsonResponse({'status': 'error', 'message': 'Cart is empty.'}, status=400)
             
        for item in cart_items:
            # Create an order for each item (simplest approach for now)
            # Ideally we would have Order -> OrderItems
            for _ in range(item.quantity):
                Order.objects.create(
                    user=request.user,
                    product=item.product,
                    full_name=full_name,
                    phone_number=phone_number,
                    email=email,
                    address=address
                )
        # Clear cart
        cart_items.delete()

    return JsonResponse({'status': 'success', 'message': 'Order placed successfully!'})

@login_required(login_url='login')
@require_POST
def delete_order_group(request, user_id):
    """Delete all orders for a specific user (admin only)"""
    if not request.user.is_staff:
        return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
    
    # Delete all orders for the specified user
    Order.objects.filter(user_id=user_id).delete()
    return redirect('admin_panel')

@login_required(login_url='login')
@require_POST
def delete_contact_message(request, message_id):
    """Delete a contact message (admin only)"""
    if not request.user.is_staff:
        return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
    
    # Delete the contact message
    message = get_object_or_404(ContactMessage, id=message_id)
    message.delete()
    return redirect('admin_panel')


@require_POST
def chatbot_message(request):
    """
    Handle chatbot messages and return responses from Gemini API
    """
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '')
        
        if not user_message:
            return JsonResponse({'error': 'No message provided'}, status=400)
        
        # Get response from Gemini API
        response_text = get_gemini_response(user_message)
        
        return JsonResponse({
            'response': response_text,
            'status': 'success'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        print(f"Chatbot error: {e}")
        return JsonResponse({
            'response': "I'm having trouble right now. Please browse our shop or contact our team.",
            'status': 'error'
        })

@require_POST
def submit_contact_form(request):
    """
    Handle contact form submission
    """
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()
        
        # Validation
        if not name:
            return JsonResponse({'status': 'error', 'message': 'Name is required'}, status=400)
        
        if not email:
            return JsonResponse({'status': 'error', 'message': 'Email is required'}, status=400)
        
        if not message:
            return JsonResponse({'status': 'error', 'message': 'Message is required'}, status=400)
        
        # Email validation (basic)
        if '@' not in email or '.' not in email:
            return JsonResponse({'status': 'error', 'message': 'Please enter a valid email address'}, status=400)
        
        # Save to database
        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )
        
        return JsonResponse({
            'status': 'success',
            'message': 'Thank you for contacting us! We will get back to you soon.'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)
    except Exception as e:
        print(f"Contact form error: {e}")
        return JsonResponse({
            'status': 'error',
            'message': 'An error occurred. Please try again later.'
        }, status=500)
