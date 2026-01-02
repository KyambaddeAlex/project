from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def room(request):
    return render(request,'room.html' )

def change_password(request):
    return render(request, 'change_password.html')
def check_balance(request):
    return render(request, 'check_balance.html')

def get_loan(request):
    return render(request, 'get_loan.html')



