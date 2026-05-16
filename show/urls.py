from django.urls import path
from .views import home,about,service,signup,login
urlpatterns=[
    path("",home , name="home"),
    path("about/",about, name="about"),
    path("service/",service, name="service"),
    path("signup/",signup, name="signup"),
    path("login/",login, name="login")
]