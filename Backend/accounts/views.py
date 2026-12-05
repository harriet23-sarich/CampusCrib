from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie, csrf_protect
from django.middleware.csrf import get_token

from .forms import StudentRegistrationForm
from properties.models import Property
from requests.models import PropertyRequest


def register_view(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            # Every person using this registration form is a student
            user.role = 'STUDENT'

            # Hash the password before saving
            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            messages.success(
                request,
                'Registration successful! You can now log in.'
            )

            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {
            'form': form
        }
    )

@login_required
def student_dashboard(request):

    if request.user.role != 'STUDENT':
        messages.error(
            request,
            'Only students can access the student dashboard.'
        )
        return redirect('login')

    available_properties = Property.objects.filter(
        is_available=True
    ).prefetch_related(
        'images'
    ).order_by(
        '-created_at'
    )

    my_requests = PropertyRequest.objects.filter(
        student=request.user
    )

    context = {
        'available_properties_count': available_properties.count(),

        'my_requests_count': my_requests.count(),

        'pending_requests_count': my_requests.filter(
            status=PropertyRequest.Status.PENDING
        ).count(),

        'accepted_requests_count': my_requests.filter(
            status=PropertyRequest.Status.ACCEPTED
        ).count(),

        'properties': available_properties[:3],
    }

    return render(
        request,
        'accounts/student_dashboard.html',
        context
    )

@login_required
def landlord_dashboard(request):

    if request.user.role != 'LANDLORD':
        messages.error(
            request,
            'Only landlords can access the landlord dashboard.'
        )
        return redirect('login')

    properties = Property.objects.filter(
        landlord=request.user
    ).prefetch_related(
        'images'
    ).order_by(
        '-created_at'
    )

    landlord_requests = PropertyRequest.objects.filter(
        property__landlord=request.user
    ).select_related(
        'student',
        'property'
    ).order_by(
        '-created_at'
    )

    context = {
        'total_properties': properties.count(),

        'available_properties': properties.filter(
            is_available=True
        ).count(),

        'unavailable_properties': properties.filter(
            is_available=False
        ).count(),

        'total_requests': landlord_requests.count(),

        'pending_requests': landlord_requests.filter(
            status=PropertyRequest.Status.PENDING
        ).count(),

        'accepted_requests': landlord_requests.filter(
            status=PropertyRequest.Status.ACCEPTED
        ).count(),

        'rejected_requests': landlord_requests.filter(
            status=PropertyRequest.Status.REJECTED
        ).count(),

        'properties': properties[:5],

        'requests': landlord_requests[:5],
    }

    return render(
        request,
        'accounts/landlord_dashboard.html',
        context
    )

@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        messages.error(
            request,
            'Only administrators can access this dashboard.'
        )
        return redirect('login')

    User = get_user_model()

    context = {
        'total_students': User.objects.filter(
            role='STUDENT'
        ).count(),

        'total_landlords': User.objects.filter(
            role='LANDLORD'
        ).count(),

        'total_properties': Property.objects.count(),

        'available_properties': Property.objects.filter(
            is_available=True
        ).count(),

        'total_requests': PropertyRequest.objects.count(),

        'pending_requests': PropertyRequest.objects.filter(
            status=PropertyRequest.Status.PENDING
        ).count(),
    }

    return render(
        request,
        'accounts/admin_dashboard.html',
        context
    )

@login_required
def my_requests(request):

    if request.user.role != 'STUDENT':
        messages.error(
            request,
            'Only students can access their requests.'
        )
        return redirect('login')

    student_requests = PropertyRequest.objects.filter(
        student=request.user
    ).select_related(
        'property'
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'accounts/my_requests.html',
        {
            'requests': student_requests
        }
    )

@ensure_csrf_cookie
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_superuser:
                redirect_url = '/accounts/admin-dashboard/'

            elif user.role == 'LANDLORD':
                redirect_url = '/accounts/landlord-dashboard/'

            elif user.role == 'STUDENT':
                redirect_url = '/accounts/dashboard/'

            else:
                logout(request)
                return JsonResponse({
                    'success': False,
                    'message': 'Your account has an unrecognised role.'
                }, status=403)

            # React login request
            if request.headers.get('Accept') == 'application/json':
                return JsonResponse({
                    'success': True,
                    'redirect_url': redirect_url
                })

            # Traditional Django login
            messages.success(request, 'Welcome to CampusCrib!')
            return redirect(redirect_url)

        else:

            if request.headers.get('Accept') == 'application/json':
                return JsonResponse({
                    'success': False,
                    'message': 'Invalid username or password.'
                }, status=400)

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')