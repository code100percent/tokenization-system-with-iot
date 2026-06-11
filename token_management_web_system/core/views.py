from django.shortcuts import render ,redirect
from django.http import JsonResponse
from .models import Organisation , TokenService
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# pages views
def landing(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'core/landing.html', {'credential_error': request.session.pop('error', False)})

def home(request):
    if not request.user.is_authenticated:
        return redirect('landing')
    content = {
        'token_services': TokenService.objects.filter(organisation__admin=request.user)
    }
    return render(request, 'core/home.html', content)

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('landing')
    content = {

    } 
    return render(request, 'core/dashboard.html', content)

## pages views for services
def generate_tokens(request):
    if request.method == 'POST':
        service_name = request.POST.get('service_name')
        num_tokens = request.POST.get('num_tokens')
        end_time = request.POST.get('end_time')
        organisation = Organisation.objects.get(admin=request.user)
        token_service = TokenService.objects.create(
            organisation=organisation,
            service_name=service_name,
            num_tokens=num_tokens,
            end_time=end_time
        )
        token_service.save()
        # Handle token generation logic here
        return redirect('home')
    return render(request, 'core/generate_tokens.html')

def token_service_detail(request, TokenService_pk):
    if not request.user.is_authenticated:
        return redirect('landing')
    token_service = TokenService.objects.get(pk=TokenService_pk)
    return render(request, 'core/token_service_detail.html', {'token_service': token_service})

def client_token_service_detail(request, TokenService_pk):
    context = {
        'token_service': TokenService.objects.get(pk=TokenService_pk)
    }
    return render(request, 'core/client_token_service_detail.html', context)

def get_token(request):
    if request.method == 'POST':
        pass
        
## user generation and authentication views 
def register_organisation(request):
    if request.method == 'POST':
        org_name = request.POST.get('org_name').strip()
        admin_username = request.POST.get('admin_username').strip()
        admin_email = request.POST.get('admin_email').strip()
        admin_password = request.POST.get('admin_password')
        if User.objects.filter(username=admin_username).exists() or User.objects.filter(email=admin_email).exists():
            request.session['error'] = 'Registration Failed : Username or Email already exists.'
            return redirect('landing')

        # Handle registration logic here
        user = User.objects.create_user(username=admin_username, email=admin_email, password=admin_password)
        user.save()
        organisation = Organisation.objects.create(org_name=org_name, admin=user)
        organisation.save()
        login(request, user)
        request.session['organisation_name'] = org_name
        return redirect('home')
    return redirect('landing')

def login_organisation(request):
    if request.method == 'POST':
        username = request.POST.get('login_username').strip()
        password = request.POST.get('login_password').strip()
        print(username, password)
        user = User.objects.filter(username=username)

        user = authenticate(request,username=username, password=password)

        if user is not None:
            login(request, user)
            request.session['organisation_name'] = Organisation.objects.get(admin=user).org_name
            return redirect('home')
        else:
            request.session['error'] = 'Login Failed : Invalid email or password.'
            return redirect('landing')
    return redirect('landing')

def logout_organisation(request):
    if request.user.is_authenticated:
        return redirect('landing')
    logout(request)
    return redirect('landing')
