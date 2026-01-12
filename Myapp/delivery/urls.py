
from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.index),
    path('open_signup', views.open_signup, name='open_signup'),
    path('open_signin', views.open_signin, name='open_signin'),
    path('signup', views.signup, name='signup'),
    path('signin', views.signin, name='signin'),
    path('open_add_restaurant', views.open_add_restaurant, name='open_add_restaurant'),
    path('add_restaurant', views.add_restaurant, name='add_restaurant'),
    path('open_show_restaurant', views.open_show_restaurant, name='open_show_restaurant'),
    path('open_update_restaurant/<int:restaurant_id>', views.open_update_restaurant, name='open_update_restaurant'),  
    path('update_restaurant/<int:restaurant_id>', views.update_restaurant, name='update_restaurant'), 
    path('delete_restaurant/<int:restaurant_id>', views.delete_restaurant, name='delete_restaurant'), 
    path('open_update_menu/<int:restaurant_id>', views.open_update_menu, name='open_update_menu'), 
    path('open_add_menu_item/<int:restaurant_id>/',views.open_add_menu_item,name='open_add_menu_item'),
    path('add_menu_item/<int:restaurant_id>/',views.add_menu_item,name='add_menu_item'),
    path('update_item/<int:item_id>/', views.update_item, name='update_item'),
    path('delete_item/<int:item_id>/', views.delete_item, name='delete_item'),
    path('view_menu/<int:restaurant_id>/<str:username>', views.view_menu, name='view_menu'),
    path('add_to_cart/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('show_cart/', views.show_cart, name='show_cart'),
    path('increase_qty/<int:cart_id>/', views.increase_qty, name='increase_qty'),
    path('decrease_qty/<int:cart_id>/', views.decrease_qty, name='decrease_qty'),
    path('remove_from_cart/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('profile/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('logout/', views.logout_user, name='logout'),
    path('customer_home/', views.customer_home, name='customer_home'),
    path('customer_menu/<int:restaurant_id>/<str:username>/',views.customer_menu,name='customer_menu'),
    path('admin_home/', views.admin_home, name='admin_home'),
    path('checkout/<str:username>/', views.checkout, name='checkout'),
    path('orders/<str:username>/', views.orders, name='orders'),
    path('order-history/', views.order_history, name='order_history'),
    path('about/', views.about, name='about'),

]

 