from django import forms 
from .models import Tb_products


class Contactform(forms.Form):
    name=forms.CharField(max_length=20)
    email=forms.EmailField()
    message=forms.CharField(widget= forms.Textarea)


class Productform(forms.ModelForm):
    class Meta :
        model= Tb_products
        fields='__all__'   #to fetch all feild in model

