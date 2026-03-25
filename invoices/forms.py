from django import forms
from .models import Customer, Product, Invoice, InvoiceProduct

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'phone']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price']

class InvoiceProductForm(forms.ModelForm):
    class Meta:
        model = InvoiceProduct
        fields = ['product', 'name', 'price', 'quantity', 'total']

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = [
            'customer', 'gst_enabled', 'discount_type', 'discount_value',
            'subtotal', 'gst_amount', 'total'
        ]
