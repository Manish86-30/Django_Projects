from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import logout, login, authenticate
from django.contrib.auth import get_user_model

# import this for sending email to user
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import EmailMessage
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from .forms import RegistrationForm, UserLoginForm, ChangePasswordForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash

# Create your views here.



@login_required(login_url='login')
def homepage(request):
    return render(request, 'home.html')


def register_page(request):
    form = RegistrationForm()

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()

            current_site = get_current_site(request)

            message = render_to_string(
                'authentication/activate_email_message.html',
                {
                    'user': user,
                    'domain': current_site.domain,
                    'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                    'token': default_token_generator.make_token(user),
                }
            )

            email = EmailMessage(
                "Activate your account",
                message,
                to=[user.email],
            )

            email.content_subtype = "html"
            email.send()

            messages.success(request, "Account created. Please verify your email.")
            return redirect('check')

        else:
            messages.error(request, "Account creation failed. Please correct the errors.")

    return render(request, 'register.html', {'form': form})



def email_sent(request):
    return render(request, 'authentication/email_sent.html')



def login_page(request):
    if request.method == "POST":
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")


            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("home")  # or your dashboard
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = UserLoginForm()
    return render(request, "login.html", {"form": form})



@login_required(login_url='login')
def logout_page(request):
    logout(request)
    return redirect('login')



def activate(request, uidb64, token):
    User = get_user_model()
    
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return render(request, 'authentication/activation_successful.html')
    else:
        return render(request, 'authentication/activation_unsuccessful.html')
    



@login_required
def change_password(request):
    if request.method == "POST":
        form = ChangePasswordForm(request.POST)

        if form.is_valid():
            old_password = form.cleaned_data['old_password']
            new_password = form.cleaned_data['new_password']
            confirm_password = form.cleaned_data['confirm_password']

            user = request.user

            # Check old password
            if not user.check_password(old_password):
                messages.error(request, "Old password is incorrect")
                return render(request, "change_password.html", {"form": form})

            # Check new password match
            if new_password != confirm_password:
                messages.error(request, "New passwords do not match")
                return render(request, "change_password.html", {"form": form})

            # Set new password
            user.set_password(new_password)
            user.save()

            update_session_auth_hash(request, user)

            messages.success(request, "Password updated successfully")
            return redirect("login")

    else:
        form = ChangePasswordForm()

    return render(request, "change_password.html", {"form": form})