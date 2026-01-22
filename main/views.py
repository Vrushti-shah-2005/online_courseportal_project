from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Course,Enrollment
from django.contrib import messages
from django.contrib.auth.models import User

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'main/register.html')




@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, 'main/my_courses.html', {'enrollments': enrollments})

def home(request):
    total_courses = Course.objects.count()
    my_enrollments = 0
    if request.user.is_authenticated:
        my_enrollments = Enrollment.objects.filter(user=request.user).count()

    return render(request, 'main/home.html', {
        'total_courses': total_courses,
        'my_enrollments': my_enrollments
    })

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    return render(request,'main/contact.html')

def courses(request):
    return render(request, 'main/courses.html')

def login_view(request):
    return render(request, 'main/login.html')

def course_detail(request, id):
    return render(request, 'main/course_detail.html', {'course_id': id})

def courses(request):
    course_list = Course.objects.all()
    return render(request, 'main/courses.html', {'courses': course_list})

def course_detail(request, id):
    course = Course.objects.get(id=id)
    return render(request, 'main/course_detail.html', {'course': course})

def login_page(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'main/login.html')


def logout_page(request):
    logout(request)
    return redirect('home')

@login_required
def enroll_course(request, id):
    course = Course.objects.get(id=id)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect('my_courses')

# views.py
def dashboard(request):
    user = request.user

    total_courses = Course.objects.count()
    enrollments = Enrollment.objects.filter(user=user, is_completed=False)
    completed = Enrollment.objects.filter(user=user, is_completed=True)

    context = {
        "total_courses": total_courses,
        "enrollments": enrollments,
        "completed": completed,
        "enrollments_count": enrollments.count(),
        "completed_count": completed.count(),
    }

    return render(request, "dashboard.html", context)


