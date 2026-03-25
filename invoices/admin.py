
from django.contrib import admin
from .models import Customer, Product, Invoice, InvoiceProduct, CompanySettings, DailySale, MonthlySale

@admin.register(CompanySettings)
class CompanySettingsAdmin(admin.ModelAdmin):
	list_display = ('company_name', 'gst_number', 'company_phone')
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
	list_display = ('name', 'phone')
	search_fields = ('name', 'phone')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'price')
	search_fields = ('name',)

class InvoiceProductInline(admin.TabularInline):
	model = InvoiceProduct
	extra = 1
	autocomplete_fields = ['product']

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
	list_display = ('invoice_number', 'customer', 'date', 'total', 'gst_enabled')
	search_fields = ('invoice_number', 'customer__name', 'customer__phone', 'products__name')
	list_filter = ('gst_enabled', 'date')
	inlines = [InvoiceProductInline]

@admin.register(InvoiceProduct)
class InvoiceProductAdmin(admin.ModelAdmin):
	list_display = ('invoice', 'name', 'price', 'quantity', 'total')
	search_fields = ('invoice__invoice_number', 'name', 'product__name')

@admin.register(DailySale)
class DailySaleAdmin(admin.ModelAdmin):
	list_display = ('date', 'total_invoices', 'total_sales')
	search_fields = ('date',)
	date_hierarchy = 'date'

@admin.register(MonthlySale)
class MonthlySaleAdmin(admin.ModelAdmin):
	list_display = ('month', 'total_invoices', 'total_sales')
	search_fields = ('month',)
