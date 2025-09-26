from django.urls import path
from . import views

urlpatterns = [
    path("",views.home,name="home"),
    path("signup",views.signUp,name="SignUp"),
    path('login',views.login_view,name="login"),
    path('dashboard',views.dashboard,name="dashboard"),
    path('index' ,views.home,name="index"),
    path('logout',views.logout_view,name="logout"),
    path('profile',views.profile,name="profile"),
    path('UpdateWeeklyPlan',views.update_weekly_plan,name="update_weekly_plan"),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
]

