from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from .models import Expense

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    total_expense = sum(expense.amount for expense in expenses)
    return render(request, 'expenses/dashboard.html', {
        'expenses': expenses,
        'total_expense': total_expense,
    })


@login_required
def add_expense(request):
    if request.method == 'POST':
        Expense.objects.create(
            user=request.user,
            amount=request.POST['amount'],
            category=request.POST['category'],
            description=request.POST['description'],
            date=request.POST['date']
        )
        return redirect('dashboard')

    return render(request, 'expenses/add_expense.html')



@login_required
def edit_expense(request, id):
    expense = Expense.objects.get(id=id, user=request.user)

    if request.method == "POST":
        expense.amount = request.POST['amount']
        expense.category = request.POST['category']
        expense.description = request.POST['description']
        expense.date = request.POST['date']
        expense.save()
        return redirect('dashboard')

    return render(request, 'expenses/edit_expense.html', {'expense': expense})



@login_required
def delete_expense(request, id):
    expense = Expense.objects.get(id=id, user=request.user)
    if request.method == "POST":
        expense.delete()
        return redirect('dashboard')
    #no render and template for delete, just a confirmation in dashboard




from django.db.models import Sum

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    total_expense = expenses.aggregate(Sum('amount'))['amount__sum'] or 0

    # Chart data
    category_data = (
        expenses.values('category')
        .annotate(total=Sum('amount'))
    )

    categories = [item['category'] for item in category_data]
    category_totals = [item['total'] for item in category_data]

    return render(request, 'expenses/dashboard.html', {
        'expenses': expenses,
        'total_expense': total_expense,
        'categories': categories,
        'category_totals': category_totals,
    })