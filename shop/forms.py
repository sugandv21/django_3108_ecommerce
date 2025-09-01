from django import forms
from .models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "image", "stock", "category"]

class SearchForm(forms.Form):
    query = forms.CharField(required=False, label="Search")
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False, empty_label="All Categories")
