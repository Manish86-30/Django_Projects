from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForm, UserEditForm, UserAdminForm
from django.views import generic, View
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UserChangeForm
from django.contrib.auth import login, logout, authenticate
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.core.paginator import Paginator
from django.contrib import messages
from .forms import EmployeePasswordChangeForm




class homeview(ListView):
    model = Post
    template_name = 'home.html'
    ordering = ['-Post_Date']
    context_object_name = 'posts'
    paginate_by = 5


class articleview(DetailView):
    model = Post
    template_name = 'article_detail.html'


class Create_Post(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'create_post.html'
    #fields = '__all__'


class Update_view(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'update.html'
    #fields = '__all__'


class Delete_view(DeleteView):
    model = Post
    template_name = 'delete.html'
    success_url = '/'


class UserRegisterView(generic.CreateView):
    form_class = UserCreationForm
    success_url = '/login/'
    template_name = 'register.html'



class User_login(generic.View):
    def get(self, request):
        fm = AuthenticationForm()
        return render(request, 'login.html', {'form':fm})
    

    def post(self, request):
        fm = AuthenticationForm(request.user, data=request.POST)
        if fm.is_valid():
            uname = fm.cleaned_data['username']
            upass = fm.cleaned_data['password']
            user = authenticate(request, username=uname, password=upass)
            if user is not None:
                login(request, user)
                return redirect('add_post')
        
        else:
            fm = AuthenticationForm()
        return render(request, 'login.html', {'form':fm})


class User_logout(generic.View):
    def get(self, request):
        logout(request)
        return redirect('home')
    

class User_dashboard(generic.View):
    def get(self, request):
        form = UserEditForm(instance=request.user)
        return render(request, 'dashboard.html', {'form':form})
    

    def post(self, request):
        if request.method == 'POST':
            if request.user.is_superuser == True:
               form = UserAdminForm(request.POST, instance=request.user)
               users = User.objects.all()

            else:
                form = UserEditForm(request.POST, instance=request.user)
                users = None
                if form.is_valid():
                    form.save
        else:
            if request.user.is_superuser == True:
                form = UserAdminForm(instance=request.user)
                users = User.objects.all()
            else:
                form = UserEditForm(instance=request.user)
                users = None
        return render(request, 'dashboard.html', {'name':request.user, 'form':form, 'users':users})
    

class TaskList(ListView):
    model = Post
    context_object_name = 'tasks'
    template_name = 'home.html'
    paginate_by = 5
    ordering = ['-id']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        
        if query:
            queryset = queryset.filter(Title__icontains=query)
            
        return queryset



# Password Change

def change_password(request):
    if not request.user.is_authenticated:
        messages.error(request, "You must be logged in")
        return redirect("login")

    if request.method == "POST":
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        user = request.user  # ✅ correct way

        # ✅ Check old password (hashed)
        if not user.check_password(old_password):
            messages.error(request, "Old password is incorrect")
            return redirect("change_password")

        # ✅ Check new passwords match
        if new_password != confirm_password:
            messages.error(request, "New passwords do not match")
            return redirect("change_password")

        # ✅ Set new password (hashed)
        user.set_password(new_password)
        user.save()

        messages.success(request, "Password updated successfully")
        return redirect("login")

    return render(request, "change_password.html")