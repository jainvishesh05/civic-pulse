from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count
from django.core.paginator import Paginator
from .models import Issue, UserProfile
from .forms import IssueForm, CustomUserCreationForm, UserProfileForm


def home(request):
    """
    Home page displaying all reported issues.
    Includes pagination for better performance.
    """
    issues_list = Issue.objects.all()
    
    # Add pagination
    paginator = Paginator(issues_list, 10)  # Show 10 issues per page
    page_number = request.GET.get('page')
    issues = paginator.get_page(page_number)
    
    context = {
        'issues': issues,
        'total_issues': issues_list.count(),
    }
    return render(request, 'issues/home.html', context)


def issue_detail(request, issue_id):
    """
    Display detailed view of a specific issue.
    """
    issue = get_object_or_404(Issue, id=issue_id)
    context = {
        'issue': issue,
    }
    return render(request, 'issues/issue_detail.html', context)


@login_required
def report_issue(request):
    """
    Allow logged-in users to report new issues.
    Only authenticated users can access this view.
    """
    if request.method == 'POST':
        form = IssueForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reported_by = request.user
            issue.save()
            
            # Award points to user
            user_profile, created = UserProfile.objects.get_or_create(user=request.user)
            user_profile.points += 10  # Award 10 points for reporting an issue
            user_profile.save()
            
            messages.success(request, 'Issue reported successfully! You earned 10 points.')
            return redirect('issue_detail', issue_id=issue.id)
    else:
        form = IssueForm()
    
    context = {
        'form': form,
    }
    return render(request, 'issues/report_issue.html', context)


def leaderboard(request):
    """
    Display leaderboard of users ranked by number of issues reported.
    """
    # Get users with their issue counts
    leaderboard_data = User.objects.annotate(
        issue_count=Count('reported_issues')
    ).filter(issue_count__gt=0).order_by('-issue_count')
    
    # Get user profiles for points display
    user_profiles = UserProfile.objects.all()
    profile_dict = {profile.user.id: profile for profile in user_profiles}
    
    # Combine data
    leaderboard_list = []
    for user in leaderboard_data:
        profile = profile_dict.get(user.id)
        leaderboard_list.append({
            'user': user,
            'issue_count': user.issue_count,
            'points': profile.points if profile else 0,
        })
    
    context = {
        'leaderboard': leaderboard_list,
    }
    return render(request, 'issues/leaderboard.html', context)


def signup_view(request):
    """
    Handle user registration.
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to Civic Pulse!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'registration/signup.html', context)


def login_view(request):
    """
    Handle user login.
    """
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'registration/login.html', context)


def logout_view(request):
    """
    Handle user logout.
    """
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def profile_view(request):
    """
    Display user profile with their reported issues.
    """
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    user_issues = Issue.objects.filter(reported_by=request.user)
    
    context = {
        'user_profile': user_profile,
        'user_issues': user_issues,
    }
    return render(request, 'issues/profile.html', context)


@login_required
def edit_profile(request):
    """
    Allow users to edit their profile information.
    """
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=user_profile)
    
    context = {
        'form': form,
        'user_profile': user_profile,
    }
    return render(request, 'issues/edit_profile.html', context)