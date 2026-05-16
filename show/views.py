from django.shortcuts import render
def home(req):
    products=[
        {'name':'pic1', 'price':500},
        {'name':'pic2', 'price':1000},
        {'name':'pic3', 'price':1500},
        
    ]
    return render(req,'s_home.html',{'products':products})

def about(req):
    return render(req,'s_about.html')

def service(req):
    return render(req,'s_service.html')

def signup(req):
    return render(req,'s_signup.html')

def login(req):
    return render(req,'s_login.html')


# Create your views here.
