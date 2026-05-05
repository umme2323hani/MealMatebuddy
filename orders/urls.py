from django.urls import path
from . import views

urlpatterns = [

    # ===================== CART =====================
    path('add/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),

    path('increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),

    # ===================== CHECKOUT =====================
    path('checkout/', views.checkout, name='checkout'),
    path('success/', views.payment_success, name='payment_success'),

    # ===================== CUSTOMER =====================
    path('history/', views.order_history, name='order_history'),
    path('cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),

    # ===================== VENDOR =====================
    path('vendor/', views.vendor_orders, name='vendor_orders'),
    path('vendor/update/<int:order_id>/', views.update_order_status, name='update_order_status'),

    # ===================== ADMIN =====================
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
]