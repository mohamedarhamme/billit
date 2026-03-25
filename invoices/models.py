from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class CompanySettings(models.Model):
	company_name = models.CharField(max_length=255, default="BillIt Inc.")
	company_address = models.TextField(blank=True, null=True)
	company_phone = models.CharField(max_length=20, blank=True, null=True)
	company_email = models.EmailField(blank=True, null=True)
	gst_number = models.CharField(max_length=50, blank=True, null=True, help_text="Enter your company's GST Number here")

	def __str__(self):
		return self.company_name

	class Meta:
		verbose_name_plural = "Company Settings"

class Customer(models.Model):
	name = models.CharField(max_length=255)
	phone = models.CharField(max_length=20, unique=True)

	def __str__(self):
		return f"{self.name} ({self.phone})"

class Product(models.Model):
	name = models.CharField(max_length=255)
	price = models.DecimalField(max_digits=10, decimal_places=2)

	def __str__(self):
		return self.name

class Invoice(models.Model):
	customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
	user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
	date = models.DateField(default=timezone.now)
	invoice_number = models.CharField(max_length=20, unique=True)
	gst_enabled = models.BooleanField(default=False)
	discount_type = models.CharField(max_length=10, choices=[('percent', 'Percent'), ('amount', 'Amount')], default='amount')
	discount_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
	subtotal = models.DecimalField(max_digits=12, decimal_places=2)
	gst_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
	total = models.DecimalField(max_digits=12, decimal_places=2)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.invoice_number

class InvoiceProduct(models.Model):
	invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='products')
	product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
	name = models.CharField(max_length=255)
	price = models.DecimalField(max_digits=10, decimal_places=2)
	quantity = models.PositiveIntegerField()
	total = models.DecimalField(max_digits=12, decimal_places=2)

	def __str__(self):
		return f"{self.name} x {self.quantity}"

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Sum

class DailySale(models.Model):
    date = models.DateField(unique=True)
    total_invoices = models.IntegerField(default=0)
    total_sales = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Sales for {self.date}"

class MonthlySale(models.Model):
    month = models.CharField(max_length=7, unique=True, help_text="Format: YYYY-MM")
    total_invoices = models.IntegerField(default=0)
    total_sales = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Sales for {self.month}"

@receiver(post_save, sender=Invoice)
@receiver(post_delete, sender=Invoice)
def update_sales_tracking(sender, instance, **kwargs):
    date = instance.date
    if not date:
        return
        
    daily_invoices = Invoice.objects.filter(date=date)
    daily_count = daily_invoices.count()
    daily_total = daily_invoices.aggregate(s=Sum('total'))['s'] or 0.00
    
    daily_sale, _ = DailySale.objects.get_or_create(date=date)
    daily_sale.total_invoices = daily_count
    daily_sale.total_sales = daily_total
    daily_sale.save()
    
    month_str = date.strftime("%Y-%m")
    monthly_invoices = Invoice.objects.filter(date__year=date.year, date__month=date.month)
    monthly_count = monthly_invoices.count()
    monthly_total = monthly_invoices.aggregate(s=Sum('total'))['s'] or 0.00
    
    monthly_sale, _ = MonthlySale.objects.get_or_create(month=month_str)
    monthly_sale.total_invoices = monthly_count
    monthly_sale.total_sales = monthly_total
    monthly_sale.save()
