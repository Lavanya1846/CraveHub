from urllib import request
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password


import razorpay
from .models import User
from .models import Restaurant
from .models import Item
from .models import Cart
from .models import Order
from .models import OrderItem

# Create your views here.
def index(request):
    return render(request, "index.html")

def open_signup(request):
    return render(request, "signup.html")

def open_signin(request):
    return render(request, "signin.html")

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address","")
        if User.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered")
            return redirect('signup')
        try:
            user = User(username=username, password=make_password(password), email=email, mobile=mobile, address=address)
            user.save()
            return redirect("signin")
        except Exception:
            messages.error(request, "Something went wrong. Please try again.")
            return redirect('signup')
        
    return render(request, "signup.html")
    

def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.get(username=username)

            if check_password(password, user.password):
                request.session['username'] = username

                if username == 'admin':
                    return redirect('admin_home')
                else:
                    return redirect('customer_home')
            else:
                messages.error(request, "Invalid username or password")
                return redirect('signin')

        except User.DoesNotExist:
            messages.error(request, "Invalid username or password")
            return redirect('signin')

    return render(request, 'signin.html')


    
def open_add_restaurant(request):
    return render(request, "add_restaurants.html")


def add_restaurant(request):
    if request.method == "POST":
        name = request.POST.get("name")
        picture = request.POST.get("picture")
        cuisine = request.POST.get("cuisine")
        rating = request.POST.get("rating")

        if Restaurant.objects.filter(name=name).exists():
            messages.error(request, "Restaurant already exists")
            return redirect('open_add_restaurant')

        Restaurant.objects.create(
            name=name,
            picture=picture,
            cuisine=cuisine,
            rating=rating
        )
        return redirect('open_show_restaurant')



def open_show_restaurant(request):
    restaurantList = Restaurant.objects.all()
    return render(request, "show_restaurants.html", {"restaurantList" : restaurantList})


def open_update_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    return render(request, 'update_restaurants.html',{"restaurant" : restaurant})


def update_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')
        
        restaurant.name = name
        restaurant.picture = picture
        restaurant.cuisine = cuisine
        restaurant.rating = rating
        restaurant.save()

        messages.success(request, "Restaurant updated successfully")
    return redirect('open_show_restaurant')


def delete_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    restaurant.delete()
    messages.success(request, "Restaurant deleted successfully")
    return redirect('open_show_restaurant')


def open_update_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    itemList = restaurant.items.all()
    return render(request, 'update_menu.html',{"itemList" : itemList, "restaurant" : restaurant})


def open_add_menu_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    return render(request, 'add_menu_item.html', {
        'restaurant': restaurant
    })

def add_menu_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        veg_choice = request.POST.get('vegeterian')
        picture = request.POST.get('picture')

        vegeterian = True if veg_choice == 'True' else False

        if Item.objects.filter(name=name, restaurant=restaurant).exists():
            messages.error(request, "Item already exists")
            return redirect('open_add_menu_item', restaurant_id=restaurant.id)

        Item.objects.create(
            restaurant=restaurant,
            name=name,
            description=description,
            price=price,
            vegeterian=vegeterian,
            picture=picture,
        )

        return redirect('open_update_menu', restaurant_id=restaurant.id)

    return render(request, 'add_menu_item.html')


def update_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    restaurant_id = item.restaurant.id

    if request.method == "POST":
        item.name = request.POST.get('name')
        item.description = request.POST.get('description')
        item.price = request.POST.get('price')
        veg_choice = request.POST.get('vegeterian')
        item.vegeterian = True if veg_choice == 'True' else False

        item.picture = request.POST.get('picture')
        item.save()

        messages.success(request, "Item updated successfully")
        return redirect('open_update_menu', restaurant_id)

    return render(request, 'update_menu_items.html', {'item': item})



def delete_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    restaurant_id = item.restaurant.id
    item.delete()
    messages.success(request, "Item deleted successfully")
    return redirect('open_update_menu', restaurant_id)


def view_menu(request, restaurant_id, username):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    itemList = restaurant.items.all()
    return render(request, 'customer_menu.html'
                  ,{"itemList" : itemList,
                     "restaurant" : restaurant, 
                     "username":username
                    }
                )

def add_to_cart(request, item_id):
    username = request.session.get('username')
    if not username:
        return redirect('signin')
    user = get_object_or_404(User, username=username)
    item = get_object_or_404(Item, id=item_id)

    cart_item, created = Cart.objects.get_or_create(
        user=user,
        item=item
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    
    messages.success(request, "Item added to cart")
    return redirect('show_cart')


def show_cart(request):
    username = request.session.get('username')
    if not username:
        return redirect('signin')

    user = get_object_or_404(User, username=username)
    cart_items = Cart.objects.filter(user=user)

    total_price = sum(
        c.item.price * c.quantity for c in cart_items
    )

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price,
        'username': username
    })


def increase_qty(request, cart_id):
    username = request.session.get('username')
    if not username:
        return redirect('signin')

    cart_item = get_object_or_404(Cart, id=cart_id)
    cart_item.quantity += 1
    cart_item.save()

    return redirect('show_cart')

def decrease_qty(request, cart_id):
    username = request.session.get('username')
    if not username:
        return redirect('signin')

    cart_item = get_object_or_404(Cart, id=cart_id)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('show_cart')



def remove_from_cart(request, cart_id):
    username = request.session.get('username')
    if not username:
        return redirect('signin')

    get_object_or_404(Cart, id=cart_id).delete()
    
    messages.success(request, "Item removed from cart")
    return redirect('show_cart')


def profile(request):
    if 'username' not in request.session:
        return redirect('signin')

    username = request.session['username']
    user = get_object_or_404(User, username=username)

    is_admin = True if username == 'admin' else False

    return render(request, 'profile.html', {
        'user': user,
        'is_admin': is_admin
    })


def edit_profile(request):
    if 'username' not in request.session:
        return redirect('signin')

    user = get_object_or_404(User, username=request.session['username'])

    if request.method == 'POST':
        user.mobile = request.POST.get('mobile')
        user.address = request.POST.get('address')
        user.save()
        messages.success(request, "Profile updated successfully")
        return redirect('profile')

    return render(request, 'edit_profile.html', {'user': user})


def logout_user(request):
    if request.method == "POST":
        username = request.session.get('username')

        logout(request)
        request.session.flush()


        messages.success(request, "Logged out successfully")

        if username == 'admin':
            return redirect('signin')  
        else:
            return redirect('signin') 

    return render(request, 'logout.html')


def customer_home(request):
    username = request.session.get('username')

    if not username:
        return redirect('signin')

    search = request.GET.get('search')

    if search:
        restaurantList = Restaurant.objects.filter(
            name__icontains=search
        )
    else:
        restaurantList = Restaurant.objects.all()

    return render(
        request,
        'customer_home.html',
        {
            'restaurantList': restaurantList,
            'username': username
        }
    )


def customer_menu(request, restaurant_id, username):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    search = request.GET.get('search')
    veg_filter = request.GET.get('veg')
    sort = request.GET.get('sort')

    items = Item.objects.filter(restaurant=restaurant)

    if search:
        items = items.filter(name__icontains=search)

    if veg_filter == 'veg':
        items = items.filter(vegeterian=True)
    elif veg_filter == 'nonveg':
        items = items.filter(vegeterian=False)

    if sort == 'low':
        items = items.order_by('price')
    elif sort == 'high':
        items = items.order_by('-price')

    return render(
        request,
        'customer_menu.html',
        {
            'restaurant': restaurant,
            'items': items,
            'username': username
        }
    )

def admin_home(request):
    return render(request, 'admin_home.html')


def checkout(request, username):
    customer = get_object_or_404(User, username=username)
    cart_items = Cart.objects.filter(user=customer)

    total_price = sum(c.item.price for c in cart_items)

    if total_price == 0:
        return render(request, 'checkout.html', {
            'error': 'Your cart is empty!'
        })

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    order_data = {
        'amount': int(total_price * 100), 
        'currency': 'INR',
        'payment_capture': '1'
    }

    order = client.order.create(data=order_data)

    return render(request, 'checkout.html', {
        'username': username,
        'cart_items': cart_items,
        'total_price': total_price,
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
        'order_id': order['id'],
        'amount': total_price,
    })


def orders(request, username):
    user = get_object_or_404(User, username=username)
    cart_items = Cart.objects.filter(user=user)

    if not cart_items.exists():
        messages.error(request, "No items in cart")
        return redirect('customer_home')

    total_price = sum(
        c.item.price * c.quantity for c in cart_items
    )
    payment_method = request.POST.get('payment_method')

    if payment_method == 'COD':
        payment_status = 'PENDING'
    else:
        payment_method = 'RAZORPAY'
        payment_status = 'PAID'
    order = Order.objects.create(
        user=user,
        total_price=total_price,
        payment_method=payment_method,
        payment_status=payment_status
    )
    for cart in cart_items:
        OrderItem.objects.create(
            order=order,
            item_name=cart.item.name,
            price=cart.item.price,
            quantity=cart.quantity
        )
    cart_items.delete()

    messages.success(request, "Order placed successfully")

    return render(request, 'orders.html', {
        'order': order
    })


def order_history(request):
    username = request.session.get('username')
    if not username:
        return redirect('signin')

    user = get_object_or_404(User, username=username)
    orders = Order.objects.filter(user=user).order_by('-created_at')

    return render(request, 'order_history.html', {
        'orders': orders
    })




def about(request):
    return render(request, 'about.html')
