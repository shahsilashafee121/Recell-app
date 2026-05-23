from django.urls import path
from myapp import views
from myapp.views import forgotpassword, reset_password
from .views import checkout, payment_success ,payment_success_page,order_success_page
from .views import wishlist, add_to_wishlist, remove_from_wishlist


urlpatterns = [
    path('',views.home,name='home'),
    path('store/',views.store,name='store'),
    path('store/category/<slug:category_slug>/', views.store, name='products_by_category'),
    path('store/category/<slug:category_slug>/<slug:product_slug>/', views.product_detail, name='products_detail'),
    path('store/search/',views.search,name='search'),
    path('cart/',views.cart,name='cart'),
    path('add_cart/<int:product_id>/',views.add_cart,name='add_cart'),
    path('remove-from-cart/<int:cart_item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:cart_item_id>/<str:action>/', views.update_cart_item_quantity, name='update_cart_item'),
    path('cart-item-count/', views.cart_item_count, name='cart_item_count'),
    path('register/',views.register,name='register'),
    path('log/',views.log,name='log'),
    path('logouts/',views.logouts,name='logouts'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('forgotpassword/',views.forgotpassword,name='forgotpassword'),
    path('reset-password/<str:token>/',reset_password, name='reset_password'),
    path('checkout/',views.checkout,name='checkout'),
    path('submit_review/<int:product_id>/',views.submit_review,name='submit_review'),
    path("payment-success/", payment_success, name="payment_success"),  
    path("payment-success/<int:order_id>/", payment_success_page, name="payment_success_page"),  
    path("order-success/", order_success_page, name="order_success_page"), 
    path("my-orders/", views.my_orders, name="my_orders"),  
    path("edit_profile/", views.edit_profile, name="edit_profile"), 


    path('wishlist/', wishlist, name='wishlist'),
    path('wishlist/add/<int:product_id>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', remove_from_wishlist, name='remove_from_wishlist'),


]