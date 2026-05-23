from .models import Category
from .models import Cart,Cartitem
from .utils import cart_id
from .models import Wishlist

def wishlist_count(request):
    if request.user.is_authenticated:
        count = Wishlist.objects.filter(user=request.user).count()
        print(f"Wishlist count for {request.user.user_name}: {count}")  # Debugging
    else:
        count = 0
        print("Wishlist count for Anonymous User: 0")  # Debugging for anonymous users

    return {'wishlist_count': count}
def menu_links(request):
    links = Category.objects.all()
    return dict(links=links)

def counter(request):
    cart_count = 0
    if 'admin' in request.path:
        return {}

    try:
        cart_id_value = cart_id(request)  
        cart = Cart.objects.filter(cart_id=cart_id_value).first()  
        
        if cart:
            cart_items = Cartitem.objects.filter(cart=cart)  
            
            for cart_item in cart_items:
                cart_count += cart_item.quantity  

    except Cart.DoesNotExist:
        cart_count = 0  

    return dict(cart_count=cart_count)
