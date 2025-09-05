from django.urls import path
from . import views

app_name = 'issues'

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('issue/<int:issue_id>/', views.issue_detail, name='issue_detail'),
    path('report/', views.report_issue, name='report_issue'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),
    
    # User profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]
