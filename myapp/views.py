from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse
from myapp.models import Product,Account
from myapp.models import Category
from myapp.models import  Cart, Cartitem
import uuid
from django.contrib import messages,auth
from .utils import cart_id 
from django.http import JsonResponse
from django.core.paginator import EmptyPage,PageNotAnInteger,Paginator
from .forms import RegistrationForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from django.contrib.auth.hashers import make_password
from .forms import ReviewForms,ReviewRating,UserForm,UserProfileForm
from myapp.models import Order,UserProfile
from django.core.exceptions import ObjectDoesNotExist
from .models import Wishlist
from .forms import ProductForm, ProductImageForm
from .models import  ProductImage



# Create your views here.
def home(request):
    products =Product.objects.all().filter(is_available=True)
    
    context = {
        'products': products,
        }
    
    return render(request,'home.html',context)

@login_required(login_url='login')
def dashboard(request):
    return render(request,'accounts/dashboard.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            email = form.cleaned_data.get('email', '')  # Ensure email is retrieved first
            user_name = email.split('@')[0]  # Fix user_name extraction
            phone_number = form.cleaned_data.get('phone_number', '')
            password = form.cleaned_data.get('password', '')

            user = Account.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                user_name=user_name,  # Ensure user_name is included
                email=email
            )
            user.set_password(password)
            user.phone_number = phone_number
            user.save()

            # USER ACTIVATION

            
            messages.success(request, 'Registration successful')

            
    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def log(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        user = auth.authenticate(email=email, password=password)

        if user is not None:
            try:
                print('Entering try block...')
                cart = Cart.objects.filter(cart_id=cart_id(request)).first()  # Avoid DoesNotExist error

                if not cart:
                    print('No cart found, creating a new cart...')
                    cart = Cart.objects.create(cart_id=cart_id(request))

                # Check if cart items exist
                is_cart_items_exists = Cartitem.objects.filter(cart=cart).exists()
                print(f"Cart items exist: {is_cart_items_exists}")

                if is_cart_items_exists:
                    cart_items = Cartitem.objects.filter(cart=cart)
                    print(f"Cart items before assigning user: {cart_items.count()}")

                    for item in cart_items:
                        print(f"Assigning user {user} to cart item {item.id}...")
                        item.user = user  # Assign the logged-in user
                        item.save()

                    print("Updated cart items:", Cartitem.objects.filter(user=user).count())  # Debugging

            except Exception as e:
                print(f"Error updating cart items: {e}")

            auth.login(request, user)
            messages.success(request, 'You are logged in')
            return redirect('dashboard')

        else:
            messages.error(request, 'Invalid email or password')
            return redirect('log')

    return render(request, 'accounts/login.html')

@login_required(login_url= 'log')
def logouts(request):
    auth.logout(request)
    messages.success(request,'You are logged out')
    return redirect('log')
    return render(request,'accounts/logout.html')

# ----------categoriee section----------
def store(request,category_slug=None):
    categories= None
    products=None

    if category_slug !=None:
        categories=get_object_or_404(Category,slug=category_slug)
        products = Product.objects.filter(category=categories, is_available=True).order_by('id') 
        paginator = Paginator(products, 8)  
        page_number = request.GET.get('page')  
        page_obj = paginator.get_page(page_number)  
        Product_count=products.count()
    else:
        products = Product.objects.filter(is_available=True).order_by('id')  
        paginator = Paginator(products, 8)  
        page_number = request.GET.get('page')  
        page_obj = paginator.get_page(page_number)  

        
    context = {
        'page_obj': page_obj,
        'products': page_obj,
        'Product_count':products.count()
        }
    return render(request,'store/store.html',context)


def product_detail(request, category_slug, product_slug):
    try:
        single_product = get_object_or_404(Product, category__slug=category_slug, slug=product_slug)

        # Fetch all related images
        product_images = single_product.product_images.all()

        # Fetch approved reviews
        reviews = ReviewRating.objects.filter(product=single_product, status=True)

    except Exception as e:
        print("Error:", e)  
        return render(request, 'store/product_not_found.html', {"error": str(e)})  

    context = {
        'single_product': single_product,
        'product_images': product_images,
        'reviews': reviews,
    }
    return render(request, 'store/product_detail.html', context)

#---------------------------------------------CART----------------------------

def cart_id(request):
    cart_id = request.session.get('cart_id', None)
    if not cart_id:
        cart_id = str(uuid.uuid4())  # Generate a unique cart ID
        request.session['cart_id'] = cart_id
    return cart_id



@login_required
def add_cart(request,product_id):
    
    product = get_object_or_404(Product, id=product_id)  

    # Get or create cart
    cart, created = Cart.objects.get_or_create(cart_id=cart_id(request))
    
    if request.user.is_authenticated:
        cart.user = request.user  # Link to authenticated user
        cart.save()

    # Check if the product already exists in the cart
    existing_cart_item = Cartitem.objects.filter(product=product, cart=cart).first()

    if existing_cart_item:
        existing_cart_item.quantity += 1  
        existing_cart_item.save()
    else:
        # Add a new item to the cart without variations
        cart_item = Cartitem.objects.create(product=product, quantity=1, cart=cart)
        cart_item.save()

    return redirect('cart')

@login_required
def cart(request, total=0, quantity=0, cart_items=None, tax=0, grand_total=0):
    cart = Cart.objects.filter(cart_id=cart_id(request)).first()

    if not cart:
        cart_items = []
        total = 0
        quantity = 0
        tax = 0
        grand_total = 0
    else:
        cart_items = Cartitem.objects.filter(cart=cart, is_active=True)
        for cart_item in cart_items:
            total += cart_item.product.price * cart_item.quantity
            quantity += cart_item.quantity

        tax_percentage = 18  # Example: 18% tax
        tax = (total * tax_percentage) / 100
        grand_total = total + tax

    context = {
        'total': total,
        'quantity': quantity,
        'cart_items': cart_items,
        'tax': tax,
        'grand_total': grand_total,
    }
    return render(request, 'store/cart.html', context)

def cart_id(request):
    cart_id = request.session.get('cart_id', None)
    if not cart_id:
        cart_id = str(uuid.uuid4())  # Generate a unique cart ID
        request.session['cart_id'] = cart_id
    return cart_id



def cart_view(request):
    cart = Cart.objects.filter(cart_id=cart_id(request)).first()
    
    if not cart:
        return render(request, 'cart.html', {'cart_items': [], 'total': 0, 'quantity': 0, 'tax': 0, 'grand_total': 0})

    cart_items = Cartitem.objects.filter(cart=cart, is_active=True)

    total = sum(item.product.price * item.quantity for item in cart_items)
    quantity = sum(item.quantity for item in cart_items)
    tax = total * 0.18  # 18% tax
    grand_total = total + tax

    context = {
        'cart_items': cart_items,
        'total': total,
        'quantity': quantity,
        'tax': tax,
        'grand_total': grand_total,
    }
    return render(request, 'cart.html', context)

def update_cart_item_quantity(request, cart_item_id, action):
    try:
        cart_item = Cartitem.objects.get(id=cart_item_id)
        if action == 'increment':
            cart_item.quantity += 1
        elif action == 'decrement' and cart_item.quantity > 1:
            cart_item.quantity -= 1
        cart_item.save()
        messages.success(request, f'Updated {cart_item.product.Product_name} quantity.')

    except Cartitem.DoesNotExist:
        messages.error(request, 'Item not found in cart.')
    return redirect('cart')

def remove_from_cart(request, cart_item_id):
    try:
        cart_item = Cartitem.objects.get(id=cart_item_id)
        cart_item.delete()
    except Cartitem.DoesNotExist:
        pass
    return redirect('cart')



def cart_item_count(request):
    cart_count = 0
    cart_id_value = request.session.get('cart_id')

    if cart_id_value:
        cart = Cart.objects.filter(cart_id=cart_id_value).first()
        if cart:
            cart_items = Cartitem.objects.filter(cart=cart)
            cart_count = sum(item.quantity for item in cart_items)

    return JsonResponse({'cart_count': cart_count})


def search(request):
   
    products = [] 
    Product_count = 0  
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']  
        if keyword:
            products = Product.objects.order_by('-created_date').filter(Product_name__icontains=keyword)
            Product_count = products.count()  

    context = {
        'products': products,
        'Product_count': Product_count,  
        'keyword': keyword if 'keyword' in request.GET else '',
    }
    return render(request, 'store/store.html', context)

# .......................................LOGIN SECTION............

def forgotpassword(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        
        # Check if the email exists in the database
        if Account.objects.filter(email=email).exists():
            user = Account.objects.get(email=email)
            
            # Generate a unique token (UUID)
            reset_token = str(uuid.uuid4())
            
            # Save the token in the user's model (Ensure 'reset_token' exists in your model)
            user.reset_token = reset_token
            user.save()

            # Generate reset link dynamically
            reset_link = request.build_absolute_uri(reverse('reset_password', args=[reset_token]))

            # Send reset email
            subject = 'Password Reset Request'
            message = f"Click the link below to reset your password:\n\n{reset_link}"
            from_email = settings.EMAIL_HOST_USER
            send_mail(subject, message, from_email, [email], fail_silently=False)

            messages.success(request, 'A password reset link has been sent to your email.')
            return redirect('login')
        else:
            messages.error(request, 'Email not found. Please try again.')

    return render(request, 'accounts/forgotpassword.html')




def reset_password(request, token):
    try:
        user = Account.objects.get(reset_token=token)
        
        if request.method == 'POST':
            new_password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')

            if new_password == confirm_password:
                user.password = make_password(new_password)  
                user.reset_token = None  
                user.save()
                messages.success(request, 'Your password has been reset successfully!')
                return redirect('login')
            else:
                messages.error(request, 'Passwords do not match. Try again.')

        return render(request, 'accounts/resetpassword.html', {'token': token})

    except Account.DoesNotExist:
        messages.error(request, 'Invalid or expired reset token.')
        return redirect('forgotpassword')

def checkout(request, total=0, quantity=0, cart_items=None, tax=0, grand_total=0):
    try:
        cart = Cart.objects.get(cart_id=cart_id(request))
        cart_items = Cartitem.objects.filter(cart=cart, is_active=True)

        for cart_item in cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            quantity += cart_item.quantity

        tax_percentage = 18  # Example: 18% tax
        tax = (total * tax_percentage) / 100
        grand_total = total + tax

    except Cartitem.DoesNotExist:
        cart_items = []

    #  Fetch the latest pending order or create a new one
    order = Order.objects.filter(user=request.user, payment_status="Pending").first()

    if not order:  # If no order exists, create one
        order = Order.objects.create(
            user=request.user,
            total_amount=grand_total,
            payment_status="Pending"
        )
        print(f"✅ Order Created: {order.id}")

    print(f"DEBUG: Order ID -> {order.id}")  #  Check if order is created

    context = {
        'total': total,
        'quantity': quantity,
        'cart_items': cart_items,
        'tax': tax,
        'grand_total': grand_total,
        'tax_percentage': tax_percentage,
        'order': order,  # ✅ Ensuring order is passed
    }
    return render(request, 'store/checkout.html', context)


@login_required
def submit_review(request, product_id):
    url = request.META.get('HTTP_REFERER')
    if request.method == 'POST':
        try:
            reviews = ReviewRating.objects.get(user__id=request.user.id, product__id=product_id)
            form = ReviewForms(request.POST, instance=reviews)
            form.save()
            messages.success(request, 'Thank you! Your review has been updated.')
            return redirect(url)
        except ReviewRating.DoesNotExist:
            form = ReviewForms(request.POST)
            if form.is_valid():
                data = ReviewRating()
                data.subject = form.cleaned_data['subject']
                data.rating = form.cleaned_data['rating']
                data.review = form.cleaned_data['review']
                data.ip = request.META.get('REMOTE_ADDR')
                data.product_id = product_id
                data.user_id = request.user.id
                data.save()
                messages.success(request, 'Thank you! Your review has been submitted.')
                return redirect(url)
            

def payment_success(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone", "")
        address_line_1 = request.POST.get("address_line_1", "")
        address_line_2 = request.POST.get("address_line_2", "")
        city = request.POST.get("city", "")
        state = request.POST.get("state", "")
        order_notes = request.POST.get("order_notes", "")
        total_amount = request.POST.get("total_amount")

        # Assign user if authenticated
        user = request.user if request.user.is_authenticated else None

        #  Create the Order and assign `user`
        order = Order.objects.create(
            user=user,  # ✅ Assign the user
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            city=city,
            state=state,
            order_notes=order_notes,
            total_amount=total_amount,
            payment_status="Completed",
            is_ordered=True,
        )

        print(f"✅ Order {order.id} saved successfully with user: {order.user}")  

        #  Clear the Cart after Order is Placed
        try:
            cart = Cart.objects.get(cart_id=cart_id(request))
            Cartitem.objects.filter(cart=cart).delete()
            print("🛒 Cart has been cleared!")
        except Cart.DoesNotExist:
            print("❌ No active cart found.")

        #  Redirect to Payment Success Page
        return redirect("payment_success_page", order.id)

    return redirect("checkout")

@login_required(login_url = 'login')
def dashboard(request):
    #  Fetch orders and print for debugging
    orders = Order.objects.filter(user=request.user, is_ordered=True)
    print(f"🛒 Orders for {request.user}: {orders}")  
    print(f"✅ Order count: {orders.count()}")  

    orders_count = orders.count()

    try:
        userprofile = UserProfile.objects.get(phone_number=request.user.phone_number)
    except ObjectDoesNotExist:
        userprofile = None  

    context = {
        'orders_count': orders_count,
        'userprofile': userprofile,
    }
    return render(request, 'accounts/dashboard.html', context)


def payment_success_page(request, order_id):
    try:
        print(f"✅ Received request for Order ID: {order_id}, Method: {request.method}")  # Debugging

        order = Order.objects.get(id=order_id)

        if request.method == "GET":
            print(f"✅ Displaying Payment Success Page for Order ID: {order_id}")  # Debugging Step
            return render(request, "store/payment_success.html", {"order": order})

    except Order.DoesNotExist:
        print(f"❌ Order {order_id} Not Found - Redirecting to Checkout")
        return redirect("checkout")

    print(f"✅ Successfully Loaded Payment Success Page for Order {order_id}")


def order_success_page(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
        return render(request, "store/order_success.html", {"order": order})
    except Order.DoesNotExist:
        print("❌ Order Not Found, Redirecting to Checkout")
        return redirect("checkout")
    
def my_orders(request):
    orders = Order.objects.filter(user=request.user, is_ordered=True).order_by('-created_at')
    context ={
        'orders': orders,
    }
    return render(request,'accounts/my_orders.html',context)



@login_required(login_url='login')
def edit_profile(request):
    user_form = UserForm(instance=request.user)
    profile_form = None  

    try:
        #  Fetch profile using phone number (if it exists in both models)
        profile = UserProfile.objects.get(phone_number=request.user.phone_number)
    except (UserProfile.DoesNotExist, ObjectDoesNotExist):
        profile = None  # Handle case where profile doesn't exist

    if profile:
        profile_form = UserProfileForm(instance=profile)
    else:
        profile_form = UserProfileForm()  

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile Updated Successfully')
            return redirect('edit_profile')

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'accounts/edit_profile.html', context)


# ...................WISHLIST....................
@login_required
def wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    return render(request, 'store/wishlist.html', {'wishlist_items': wishlist_items})

@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)

    if created:
        messages.success(request, "Product added to wishlist!")
    else:
        messages.info(request, "Product is already in your wishlist.")

    return redirect('wishlist')

@login_required
def remove_from_wishlist(request, product_id):
    wishlist_item = Wishlist.objects.filter(user=request.user, product_id=product_id)
    if wishlist_item.exists():
        wishlist_item.delete()
        messages.success(request, "Product removed from wishlist.")
    
    return redirect('wishlist')

