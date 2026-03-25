from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages
from django.utils import timezone

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm, UserLoginForm, ResetPasswordForm

from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.models import User
from .forms import CustomSetPasswordForm


from .models import Book, Member, Issue, ActivityLog




# ==========================
# DASHBOARD
# ==========================
@login_required(login_url='login')
def home(request):
    issued = Issue.objects.filter(returned=False).count()
    total_books = Book.objects.count()

    context = {
        'total_books': total_books,
        'total_members': Member.objects.count(),
        'issued_books': issued,
        'available_books': total_books - issued,
        'out_of_stock': Book.objects.filter(quantity=0).count(),
    }
    return render(request, 'library/home.html', context)


# ==========================
# BOOKS
# ==========================
@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Book

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        isbn = request.POST.get('isbn')
        quantity=request.POST.get('quantity')
        

        # Check for duplicate ISBN
        if Book.objects.filter(isbn=isbn).exists():
            messages.error(request, f"A book with ISBN {isbn} already exists.")
            return render(request, 'library/book_form.html')

        # Create the book
        book = Book.objects.create(
            title=title,
            author=author,
            isbn=isbn,
            quantity=quantity
            

        )
        messages.success(request, f"Book '{title}' added successfully!")
        return redirect('book_list')  # your books list view

    return render(request, 'library/book_form.html')


@login_required
def edit_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.isbn = request.POST.get('isbn')
        book.quantity = request.POST.get('quantity')
        book.save()

        ActivityLog.objects.create(
            user=request.user,
            action=f'Edited book: {book.title}'
        )

        messages.success(request, f'Book "{book.title}" updated successfully.')
        return redirect('book_list')

    return render(request, 'library/edit_book.html', {'book': book})


@login_required
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":
        title = book.title
        book.delete()

        ActivityLog.objects.create(
            user=request.user,
            action=f'Deleted book: {title}'
        )

        messages.success(request, f'Book "{title}" deleted successfully.')
        return redirect('book_list')

    return render(request, 'library/delete_book.html', {'book': book})


# ==========================
# MEMBERS
# ==========================
@login_required
def member_list(request):
    members = Member.objects.all()
    return render(request, 'library/member_list.html', {'members': members})


@login_required
def add_member(request):
    if request.method == "POST":
        member = Member.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email')
        )

        ActivityLog.objects.create(
            user=request.user,
            action=f'Added member: {member.name}'
        )

        messages.success(request, f'Member "{member.name}" added successfully.')
        return redirect('member_list')

    return render(request, 'library/add_member.html')


@login_required
def edit_member(request, member_id):
    member = get_object_or_404(Member, id=member_id)

    if request.method == "POST":
        member.name = request.POST.get('name')
        member.email = request.POST.get('email')
        member.save()

        ActivityLog.objects.create(
            user=request.user,
            action=f'Edited member: {member.name}'
        )

        messages.success(request, f'Member "{member.name}" updated successfully.')
        return redirect('member_list')

    return render(request, 'library/edit_member.html', {'member': member})


@login_required
def delete_member(request, member_id):
    member = get_object_or_404(Member, id=member_id)

    if request.method == "POST":
        name = member.name
        member.delete()

        ActivityLog.objects.create(
            user=request.user,
            action=f'Deleted member: {name}'
        )

        messages.success(request, f'Member "{name}" deleted successfully.')
        return redirect('member_list')

    return render(request, 'library/delete_member.html', {'member': member})


# ==========================
# ISSUE & RETURN BOOKS
# ==========================
@login_required
def issue_book(request):
    if request.method == "POST":
        book = get_object_or_404(Book, id=request.POST.get('book'))
        member = get_object_or_404(Member, id=request.POST.get('member'))

        if book.quantity <= 0:
            messages.error(request, f'"{book.title}" is out of stock.')
            return redirect('issue_book')  # fixed here too

        # Create issue
        Issue.objects.create(book=book, member=member)
        book.quantity -= 1
        book.save()

        # Log activity
        ActivityLog.objects.create(
            user=request.user,
            action=f'Issued "{book.title}" to {member.name}'
        )

        messages.success(request, f'Book "{book.title}" issued to {member.name}.')

        return redirect('issued_books_list')  # fixed here


    return render(request, 'library/issue_book.html', {
        'books': Book.objects.all(),
        'members': Member.objects.all()
    })


@login_required
def issued_books_list(request):
    issued_books = Issue.objects.select_related('book', 'member').order_by('-issue_date')
    return render(request, 'library/issued_books_list.html', {
        'issued_books': issued_books
    })


@login_required
def return_book(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id, returned=False)

    if request.method == "POST":
        issue.returned = True
        issue.return_date = timezone.now().date()
        issue.save()

        book = issue.book
        book.quantity += 1
        book.save()

        ActivityLog.objects.create(
            user=request.user,
            action=f'Returned "{book.title}" by {issue.member.name}'
        )

        messages.success(request, f'Book "{book.title}" returned successfully.')
        return redirect('issued_books_list')

    return render(request, 'library/return_book.html', {'issue': issue})


# ==========================
# ACTIVITY LOGS
# ==========================

@login_required
def activity_logs(request):
    # Use 'created_at' instead of 'timestamp'
    logs = ActivityLog.objects.select_related('user').order_by('-created_at')  # latest first

    # Pagination: 10 logs per page
    paginator = Paginator(logs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }
    return render(request, 'library/activity_logs.html', context)



# ==========================
# Register Page
# ==========================

def register_page(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
        else:
            user = User.objects.create_user(
                username=email,  # or generate unique username
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password
            )
            user.save()
            messages.success(request, "Account created successfully")
            return redirect('login')

    return render(request, 'library/register.html')




# ==========================
# login Page
# ==========================

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('email')  # rename to username if not using custom user model
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)  # use 'username'
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "library/login.html")



# ==========================
# logout Page
# ==========================


@login_required
def logout_page(request):
    logout(request)
    return redirect('login')



# ==========================
# Password Change
# ==========================


@login_required
def password_page(request):
    if request.method == 'POST':
        new_password = request.POST.get('password')  # get password from input
        confirm_password = request.POST.get('confirm_password')

        if not new_password or not confirm_password:
            messages.error(request, "Please fill both fields.")
        elif new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
        else:
            request.user.set_password(new_password)
            request.user.save()
            messages.success(request, "Password changed successfully!")
            return redirect('login')  # user will need to login again

    return render(request, "library/password.html")