from django.shortcuts import render, redirect
from .forms import CustomerForm
from .models import Customer

def customer_form(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("customers_list")  # Saqlangandan keyin jadvalga yo‘naltirish
    else:
        form = CustomerForm()
    return render(request, "form.html", {"form": form})

def customers_list(request):
    customers = Customer.objects.all()
    return render(request, "table.html", {"customers": customers})