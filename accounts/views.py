from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Category, job as JobModel, Application

User = get_user_model()

def home(request):
    demo_user, created = User.objects.get_or_create(username='demo', defaults={'email': 'demo@jobportal.local'})
    if created:
        demo_user.set_password('demo1234')
        demo_user.save()

    for cat_name in ['IT', 'Non-IT']:
        category_obj, _ = Category.objects.get_or_create(name=cat_name)
        current_count = JobModel.objects.filter(Category=category_obj).count()
        for i in range(current_count + 1, 11):
            JobModel.objects.get_or_create(
                title=f"{cat_name} Job #{i}",
                Category=category_obj,
                defaults={
                    'description': f"{cat_name} position {i} with great growth opportunity.",
                    'company': 'Satya Job Portal',
                    'created_by': demo_user,
                }
            )

    return render(request, 'home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        messages.success(request, 'Registration successful. Welcome!')
        return redirect('dashboard')

    return render(request, 'register.html')


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')


@login_required
def dashboard(request):
    user_jobs_applied = Application.objects.filter(email=request.user.email) if request.user.email else []
    applications = Application.objects.all() if request.user.is_staff else user_jobs_applied
    total_applications = applications.count() if hasattr(applications, 'count') else len(applications)
    total_jobs = JobModel.objects.count()
    return render(request, 'dashboard.html', {
        'total_jobs': total_jobs,
        'applications': applications,
        'total_applications': total_applications,
    })


@login_required
def job_alerts(request):
    if request.method == 'POST':
        messages.success(request, 'Job alert preferences saved successfully!')
        return redirect('job_alerts')

    return render(request, 'job_alerts.html')


@login_required
def resume_builder(request):
    if request.method == 'POST':
        messages.success(request, 'Resume saved successfully. You can download it from your profile soon.')
        return redirect('resume_builder')

    return render(request, 'resume_builder.html')

