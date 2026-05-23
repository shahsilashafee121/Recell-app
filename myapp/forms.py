from django import forms
from .models import Account,ReviewRating,UserProfile
from .models import Product, ProductImage



class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['Product_name', 'slug', 'description', 'price', 'images', 'stock', 'category']

# ✅ Create a separate form for additional images
class ProductImageForm(forms.ModelForm):
    image = forms.FileField(required=False)

    class Meta:
        model = ProductImage
        fields = ['image']


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Enter Password'
    }))
    
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Confirm Password'
    }))
    class Meta:
        model=Account
        fields=['first_name','last_name','phone_number','email','password']

    def __init__(self, *args, **kwargs):
        super(RegistrationForm, self).__init__(*args, **kwargs)
        self.fields['first_name'].widget.attrs['placeholder']='Enter First Name'
        self.fields['last_name'].widget.attrs['placeholder']='Enter Last Name'
        self.fields['phone_number'].widget.attrs['placeholder']='Enter Phone Number'
        self.fields['email'].widget.attrs['placeholder']='Enter Email Address'
        for fields in self.fields:
            self.fields[fields].widget.attrs['class']='form-control'

    def clean(self):
        cleaned_data=super(RegistrationForm,self).clean()
        password=self.cleaned_data.get('password')
        confirm_password=self.cleaned_data.get('confirm_password')

        if password and confirm_password and password!=confirm_password:
            raise forms.ValidationError('Password does not match')
        
class ReviewForms(forms.ModelForm):
    class Meta:
        model=ReviewRating
        fields=['subject','review','rating']

class UserForm(forms.ModelForm):
    class Meta:
        model=UserProfile
        fields=['first_name','last_name','phone_number']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model=UserProfile
        fields=['address_line_1','address_line_2','city','state']