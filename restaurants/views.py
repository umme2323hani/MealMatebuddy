from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Restaurant, MenuItem


# ===================== CUSTOMER =====================

def home(request):
    restaurants = Restaurant.objects.filter(approved=True)
    return render(request, 'customer/customer_home.html', {
        'restaurants': restaurants
    })


def menu(request, restaurant_id):
    restaurant = Restaurant.objects.filter(
        id=restaurant_id,
        approved=True
    ).first()

    if not restaurant:
        return redirect('home')

    items = MenuItem.objects.filter(restaurant=restaurant)

    return render(request, 'customer/customer_menu.html', {
        'items': items,
        'restaurant': restaurant
    })


# ===================== VENDOR =====================

@login_required
def vendor_dashboard(request):
    if request.user.user_type != 'vendor':
        return redirect('home')

    restaurants = Restaurant.objects.filter(vendor=request.user)

    return render(request, 'vendor/admin_home.html', {
        'restaurants': restaurants
    })


@login_required
def add_restaurant(request):
    if request.user.user_type != 'vendor':
        return redirect('home')

    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')

        if not name or not description:
            return redirect('add_restaurant')

        Restaurant.objects.create(
            vendor=request.user,
            name=name,
            description=description,
            approved=False
        )

        return redirect('vendor_dashboard')

    return render(request, 'vendor/add_restaurant.html')


# ===================== MENU MANAGEMENT =====================

@login_required
def add_menu_item(request, restaurant_id):
    if request.user.user_type != 'vendor':
        return redirect('home')

    restaurant = Restaurant.objects.filter(id=restaurant_id).first()

    if not restaurant or restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')

        if not name or not price:
            return redirect('add_menu_item', restaurant_id=restaurant.id)

        MenuItem.objects.create(
            restaurant=restaurant,
            name=name,
            price=price
        )

        # ✅ FIX: go back to menu list
        return redirect('view_menu_items', restaurant_id=restaurant.id)

    return render(request, 'vendor/add_menu_item.html', {
        'restaurant': restaurant
    })


@login_required
def view_menu_items(request, restaurant_id):
    if request.user.user_type != 'vendor':
        return redirect('home')

    restaurant = Restaurant.objects.filter(id=restaurant_id).first()

    if not restaurant or restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    items = MenuItem.objects.filter(restaurant=restaurant)

    return render(request, 'vendor/view_menu_items.html', {
        'restaurant': restaurant,
        'items': items
    })


@login_required
def delete_menu_item(request, item_id):
    item = MenuItem.objects.filter(id=item_id).first()

    if not item or item.restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    restaurant_id = item.restaurant.id
    item.delete()

    # ✅ FIX: go back to same restaurant menu
    return redirect('view_menu_items', restaurant_id=restaurant_id)

@login_required
def update_restaurant(request, restaurant_id):
    if request.user.user_type != 'vendor':
        return redirect('home')

    restaurant = Restaurant.objects.filter(id=restaurant_id).first()

    if not restaurant or restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    if request.method == "POST":
        restaurant.name = request.POST.get('name')
        restaurant.description = request.POST.get('description')
        restaurant.save()

        return redirect('vendor_dashboard')

    return render(request, 'vendor/update_restaurant.html', {
        'restaurant': restaurant
    })

@login_required
def update_menu_item(request, item_id):
    if request.user.user_type != 'vendor':
        return redirect('home')

    item = MenuItem.objects.filter(id=item_id).first()

    if not item or item.restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    if request.method == "POST":
        item.name = request.POST.get('name')
        item.price = request.POST.get('price')
        item.save()

        return redirect('view_menu_items', restaurant_id=item.restaurant.id)

    return render(request, 'vendor/update_menu_item.html', {
        'item': item
    })

@login_required
def delete_restaurant(request, restaurant_id):
    restaurant = Restaurant.objects.filter(id=restaurant_id).first()

    if not restaurant or restaurant.vendor != request.user:
        return redirect('vendor_dashboard')

    restaurant.delete()
    return redirect('vendor_dashboard')