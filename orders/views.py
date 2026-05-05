from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Order, OrderItem
from restaurants.models import MenuItem


# ===================== CART =====================

@login_required
def add_to_cart(request, item_id):
    item = MenuItem.objects.filter(id=item_id).first()
    if not item:
        return redirect('home')

    order, created = Order.objects.get_or_create(
        customer=request.user,
        status='Pending',
        defaults={'total_price': 0}
    )

    order_item, created = OrderItem.objects.get_or_create(
        order=order,
        item=item
    )

    order_item.quantity = order_item.quantity + 1 if not created else 1
    order_item.save()

    # recalc total
    order.total_price = sum(i.get_total() for i in order.orderitem_set.all())
    order.save()

    return redirect('view_cart')


@login_required
def view_cart(request):
    order = Order.objects.filter(
        customer=request.user,
        status='Pending'
    ).first()

    return render(request, 'customer/cart.html', {'order': order})


# ===================== QUANTITY =====================

@login_required
def increase_quantity(request, item_id):
    item = OrderItem.objects.filter(
        id=item_id,
        order__customer=request.user
    ).first()

    if not item:
        return redirect('view_cart')

    item.quantity += 1
    item.save()

    item.order.total_price = sum(i.get_total() for i in item.order.orderitem_set.all())
    item.order.save()

    return redirect('view_cart')


@login_required
def decrease_quantity(request, item_id):
    item = OrderItem.objects.filter(
        id=item_id,
        order__customer=request.user
    ).first()

    if not item:
        return redirect('view_cart')

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    order = item.order
    order.total_price = sum(i.get_total() for i in order.orderitem_set.all())
    order.save()

    return redirect('view_cart')


# ===================== CHECKOUT =====================

@login_required
def checkout(request):
    order = Order.objects.filter(
        customer=request.user,
        status='Pending'
    ).first()

    if not order:
        return redirect('home')

    if request.method == "POST":
        method = request.POST.get('payment_method')

        if method == 'COD':
            order.payment_method = 'COD'
            order.payment_status = False
        else:
            order.payment_method = 'ONLINE'
            order.payment_status = True

        order.status = 'Preparing'
        order.save()

        return redirect('payment_success')

    return render(request, 'customer/checkout.html', {'order': order})


@login_required
def payment_success(request):
    return render(request, 'customer/success.html')


# ===================== ORDER HISTORY =====================

@login_required
def order_history(request):
    orders = Order.objects.filter(
        customer=request.user
    ).order_by('-id')

    return render(request, 'customer/order_history.html', {'orders': orders})


@login_required
def cancel_order(request, order_id):
    order = Order.objects.filter(
        id=order_id,
        customer=request.user
    ).first()

    if order and order.status == 'Pending':
        order.status = 'Cancelled'
        order.save()

    return redirect('order_history')


# ===================== VENDOR =====================

@login_required
def vendor_orders(request):
    if request.user.user_type != 'vendor':
        return redirect('home')

    orders = Order.objects.filter(
        orderitem__item__restaurant__vendor=request.user
    ).distinct()

    return render(request, 'vendor/orders.html', {'orders': orders})


@login_required
def update_order_status(request, order_id):
    order = Order.objects.filter(
        id=order_id,
        orderitem__item__restaurant__vendor=request.user
    ).first()

    if not order:
        return redirect('vendor_orders')

    status = request.GET.get('status')

    if status in ['Preparing', 'Out for Delivery', 'Completed']:
        order.status = status
        order.save()

    return redirect('vendor_orders')


# ===================== ADMIN =====================

@login_required
def admin_dashboard(request):
    if request.user.user_type != 'admin':
        return redirect('home')

    total_orders = Order.objects.count()

    total_revenue = Order.objects.filter(
        payment_status=True
    ).aggregate(Sum('total_price'))['total_price__sum'] or 0

    completed = Order.objects.filter(status='Completed').count()
    pending = Order.objects.filter(status='Pending').count()

    return render(request, 'admin/dashboard.html', {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'completed': completed,
        'pending': pending
    })