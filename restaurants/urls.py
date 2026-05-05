from django.urls import path
from . import views

urlpatterns = [

    # ===================== CUSTOMER =====================
    path('', views.home, name='home'),
    path('menu/<int:restaurant_id>/', views.menu, name='menu'),

    # ===================== VENDOR DASHBOARD =====================
    path('vendor/', views.vendor_dashboard, name='vendor_dashboard'),

    # ===================== RESTAURANT =====================
    path('vendor/add/', views.add_restaurant, name='add_restaurant'),
    path('vendor/update/<int:restaurant_id>/', views.update_restaurant, name='update_restaurant'),

    # ===================== MENU =====================
    path('vendor/menu/<int:restaurant_id>/', views.view_menu_items, name='view_menu_items'),
    path('vendor/menu/add/<int:restaurant_id>/', views.add_menu_item, name='add_menu_item'),
    path('vendor/menu/update/<int:item_id>/', views.update_menu_item, name='update_menu_item'),
    path('vendor/menu/delete/<int:item_id>/', views.delete_menu_item, name='delete_menu_item'),
    path('vendor/delete/<int:restaurant_id>/', views.delete_restaurant, name='delete_restaurant'),
]