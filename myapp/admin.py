from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Category
from.models import Account
from .models import Product, ProductImage
from .models import Cart,Cartitem,ReviewRating,Order,UserProfile
from .models import Wishlist
# Register your models here.

from django.contrib import admin
from .models import Product, ProductImage


class ProductImageInline(admin.TabularInline):  
    model = ProductImage
    extra = 3  
class ProductAdmin(admin.ModelAdmin):
    list_display = ('Product_name', 'price', 'stock', 'category', 'is_available')
    prepopulated_fields = {"slug": ("Product_name",)}
    inlines = [ProductImageInline]  



class AccountAdmin(UserAdmin):
    list_display=('email','first_name','last_name','user_name','last_login','is_active')
    list_display_links=('email','first_name','last_name')
    readonly_fields = ('last_login', 'date_joined')
    ordering = ('-date_joined',)

    filter_horizontal=()
    list_filter=()
    fieldsets =()


class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('Category_name',)}
    list_display = ('Category_name', 'slug')


# product
class ProductAdmin(admin.ModelAdmin):
    list_display =('Product_name','price', 'stock', 'category', 'modified_date', 'is_available')
    prepopulated_fields = {'slug': ('Product_name',)}
    
class UserPrfile(admin.ModelAdmin):
    list_display=('user','phone_number','address_line_1','address_line_2','country')


class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'added_at')  
    search_fields = ('user__username', 'product__Product_name')  
    list_filter = ('added_at',)  

admin.site.register(Category,CategoryAdmin)
admin.site.register(Account,AccountAdmin)
admin.site.register(Product,ProductAdmin)
admin.site.register(Cart)
admin.site.register(Cartitem)
admin.site.register(ReviewRating)
admin.site.register(Order)
admin.site.register(UserProfile)

admin.site.register(Wishlist, WishlistAdmin)

admin.site.register(ProductImage)





