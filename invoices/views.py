
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count, Q
from django.utils import timezone
from django.http import HttpResponse, JsonResponse
from .models import Customer, Product, Invoice, InvoiceProduct, CompanySettings
from .forms import CustomerForm, ProductForm, InvoiceForm, InvoiceProductForm
import datetime

# Products add/list view
@login_required
def products(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        if name and price:
            Product.objects.get_or_create(name=name, defaults={'price': price})
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

# Customer autocomplete for phone/number
from django.views.decorators.http import require_GET
@login_required
@require_GET
def customer_autocomplete(request):
	q = request.GET.get('q', '')
	customers = Customer.objects.filter(Q(phone__icontains=q) | Q(name__icontains=q))[:10]
	data = {'customers': [{'name': c.name, 'phone': c.phone} for c in customers]}
	return JsonResponse(data)

@login_required
def product_autocomplete(request):
    q = request.GET.get('q', '')
    products = Product.objects.filter(name__icontains=q)[:10]
    data = {'products': [{'name': p.name, 'price': str(p.price)} for p in products]}
    return JsonResponse(data)

def login_view(request):
	if request.user.is_authenticated:
		return redirect('dashboard')
	if request.method == 'POST':
		username = request.POST['username']
		password = request.POST['password']
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			return redirect('dashboard')
		else:
			messages.error(request, 'Invalid username or password')
	return render(request, 'login.html')

def logout_view(request):
	logout(request)
	return redirect('login')

@login_required
def dashboard(request):
	today = timezone.now().date()
	total_invoices = Invoice.objects.count()
	total_sales = Invoice.objects.aggregate(s=Sum('total'))['s'] or 0
	todays_invoices = Invoice.objects.filter(date=today).count()
	todays_sales = Invoice.objects.filter(date=today).aggregate(s=Sum('total'))['s'] or 0
	
	current_year = today.year
	current_month = today.month
	this_month_invoices = Invoice.objects.filter(date__year=current_year, date__month=current_month).count()
	this_month_sales = Invoice.objects.filter(date__year=current_year, date__month=current_month).aggregate(s=Sum('total'))['s'] or 0

	# Monthly sales for Chart.js
	monthly_sales = [
		Invoice.objects.filter(date__year=current_year, date__month=m).aggregate(s=Sum('total'))['s'] or 0
		for m in range(1, 13)
	]
	recent_invoices = Invoice.objects.select_related('customer').order_by('-date', '-id')[:5]
	context = {
		'total_invoices': total_invoices,
		'total_sales': total_sales,
		'todays_invoices': todays_invoices,
		'todays_sales': todays_sales,
		'this_month_invoices': this_month_invoices,
		'this_month_sales': this_month_sales,
		'monthly_sales': monthly_sales,
		'recent_invoices': recent_invoices,
	}
	return render(request, 'dashboard.html', context)

@login_required
def invoice_list(request):
	query = request.GET.get('q', '')
	invoices = Invoice.objects.all().order_by('-date', '-id')
	if query:
		invoices = invoices.filter(
			Q(customer__name__icontains=query) |
			Q(customer__phone__icontains=query) |
			Q(date__icontains=query)
		)
	return render(request, 'invoice_list.html', {'invoices': invoices, 'query': query})

@login_required
def create_invoice(request):
	today = timezone.now().date()
	date_str = today.strftime('%Y%m%d')
	last_invoice = Invoice.objects.filter(date=today).order_by('-invoice_number').first()
	if last_invoice:
		last_num = int(last_invoice.invoice_number.split('-')[-1])
		next_num = last_num + 1
	else:
		next_num = 1
	invoice_number = f"{date_str}-{next_num:03d}"

	if request.method == 'POST':
		# Customer
		customer_name = request.POST.get('customer_name')
		phone = request.POST.get('phone')
		customer, _ = Customer.objects.get_or_create(name=customer_name, phone=phone)
		# Invoice
		gst_enabled = bool(request.POST.get('gst_enabled'))
		discount_type = request.POST.get('discount_type')
		discount_value = float(request.POST.get('discount_value') or 0)
		subtotal = float(request.POST.get('subtotal') or 0)
		gst_amount = float(request.POST.get('gst_amount') or 0)
		total = float(request.POST.get('grand_total') or 0)
		invoice = Invoice.objects.create(
			customer=customer,
			user=request.user,
			date=today,
			invoice_number=invoice_number,
			gst_enabled=gst_enabled,
			discount_type=discount_type,
			discount_value=discount_value,
			subtotal=subtotal,
			gst_amount=gst_amount,
			total=total,
		)
		# Products
		names = request.POST.getlist('product_name[]')
		prices = request.POST.getlist('product_price[]')
		quantities = request.POST.getlist('product_quantity[]')
		totals = request.POST.getlist('product_total[]')
		for name, price, qty, total in zip(names, prices, quantities, totals):
			InvoiceProduct.objects.create(
				invoice=invoice,
				name=name,
				price=price,
				quantity=qty,
				total=total,
			)
		messages.success(request, 'Invoice created successfully!')
		return redirect('invoice_detail', pk=invoice.pk)

	context = {
		'today': today,
		'invoice_number': invoice_number,
	}
	return render(request, 'create_invoice.html', context)

@login_required
def invoice_detail(request, pk):
	invoice = get_object_or_404(Invoice, pk=pk)
	company = CompanySettings.objects.first()
	return render(request, 'invoice_detail.html', {'invoice': invoice, 'company': company})

@login_required
def edit_invoice(request, pk):
	# Not implemented yet, just show template
	return render(request, 'edit_invoice.html')

@login_required
def delete_invoice(request, pk):
	invoice = get_object_or_404(Invoice, pk=pk)
	if request.method == 'POST':
		invoice.delete()
		messages.success(request, 'Invoice deleted successfully.')
		return redirect('invoice_list')
	return render(request, 'delete_invoice.html', {'invoice': invoice})

@login_required
def invoice_pdf(request, pk):
	# Placeholder: PDF generation logic will be added later
	return HttpResponse('PDF generation not implemented yet.')

@login_required
def invoice_print(request, pk):
	# Placeholder: Print-friendly template logic will be added later
	return HttpResponse('Print view not implemented yet.')

@login_required
def invoice_whatsapp(request, pk):
	# Placeholder: WhatsApp share logic will be added later
	return HttpResponse('WhatsApp share not implemented yet.')
