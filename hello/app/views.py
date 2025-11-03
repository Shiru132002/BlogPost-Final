from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.db.utils import IntegrityError, OperationalError
from django.db.models import Q
from django.conf import settings
from django.contrib import messages
from .models import UserProfile, BlogPost


def home(request):
    # Fetch only 2 latest blog posts (ordered by creation date, newest first)
    latest_posts = BlogPost.objects.all().order_by('-created_at')[:2]
    context = {
        'user': request.user,
        'latest_posts': latest_posts
    }
    return render(request, 'home.html', context)


def signup(request):
    """Handle user signup. On POST create the user, log them in and redirect to signedhome.

    Uses the submitted email as the Django `username` for simplicity.
    """
    context = {
        'user': request.user
    }
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not (name and email and password):
            context['error'] = 'Please fill all fields.'
            return render(request, 'signup.html', context)

        try:
            # username used as email to avoid adding a custom user model now
            user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
        except IntegrityError:
            context['error'] = 'A user with that email already exists.'
            return render(request, 'signup.html', context)
        except OperationalError as e:
            # Surface DB errors during development to help debugging
            if getattr(settings, 'DEBUG', False):
                context['error'] = f'Database error: {e}'
            else:
                context['error'] = 'Database error. Please contact the administrator.'
            return render(request, 'signup.html', context)
        except Exception as e:
            # Include exception text in DEBUG to aid diagnosis
            if getattr(settings, 'DEBUG', False):
                context['error'] = f'Could not create user. {e}'
            else:
                context['error'] = 'Could not create user. Please try again.'
            return render(request, 'signup.html', context)

        # authenticate and log the user in
        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('signedhome')
        else:
            context['error'] = 'Signup succeeded but automatic login failed. Please log in.'
            return render(request, 'signup.html', context)

    return render(request, 'signup.html', context)


def login(request):
    """Handle user login. On success redirect to signedhome."""
    context = {
        'user': request.user
    }
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('signedhome')
        else:
            context['error'] = 'Invalid email or password.'
            return render(request, 'login.html', context)

    return render(request, 'login.html', context)


@login_required(login_url='login')
def newblog(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        category = request.POST.get('category', '').strip()
        image = request.FILES.get('image')
        image_url = request.POST.get('image_url', '').strip()
        
        if not title or not content:
            messages.error(request, 'Title and content are required.')
            context = {
                'user': request.user
            }
            return render(request, 'newblog.html', context)
        
        # Generate slug from title
        from django.utils.text import slugify
        slug = slugify(title)
        
        # Make slug unique if it already exists
        counter = 1
        original_slug = slug
        while BlogPost.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        try:
            post = BlogPost.objects.create(
                title=title,
                slug=slug,
                content=content,
                author=request.user,
                category=category,
                image=image,
                image_url=image_url if image_url and not image else None
            )
            messages.success(request, f'Blog post "{post.title}" published successfully!')
            return redirect('blog_detail', post_id=post.id)
        except Exception as e:
            messages.error(request, f'Error creating blog post: {str(e)}')
    
    context = {
        'user': request.user
    }
    return render(request, 'newblog.html', context)


def blog(request, post_id=None):
    context = {
        'user': request.user
    }
    
    # If post_id is provided, show that specific post detail
    if post_id:
        post = get_object_or_404(BlogPost, id=post_id)
        context['post'] = post
        # Get all posts excluding the current one for related reading sidebar
        blog_posts = BlogPost.objects.exclude(id=post_id).order_by('-created_at')[:5]
        context['blog_posts'] = blog_posts
        # If user is authenticated, show the authenticated blog template
        if request.user.is_authenticated:
            return render(request, 'blog.html', context)
        else:
            # If user is not authenticated, show the public blog template
            return render(request, 'public_blog.html', context)
    else:
        # Blog listing page - show 2 posts in WordPress.com style
        blog_posts = BlogPost.objects.all().order_by('-created_at')[:2]
        context['blog_posts'] = blog_posts
        if request.user.is_authenticated:
            return render(request, 'blog.html', context)
        else:
            return render(request, 'public_blog.html', context)


def signedhome(request):
    # Fetch all blog posts ordered by creation date (newest first)
    all_posts = BlogPost.objects.all().order_by('-created_at')
    context = {
        'user': request.user,
        'all_posts': all_posts
    }
    return render(request, 'signedhome.html', context)


def search(request):
    """Search view that displays results in grid card layout"""
    search_query = request.GET.get('q', '').strip()
    
    if search_query:
        # Filter posts by title, content, or category
        search_posts = BlogPost.objects.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query) |
            Q(category__icontains=search_query)
        ).order_by('-created_at')
    else:
        # If no search query, show all posts
        search_posts = BlogPost.objects.all().order_by('-created_at')
    
    context = {
        'user': request.user,
        'search_posts': search_posts
    }
    return render(request, 'search_results.html', context)


def design(request):
    context = {
        'user': request.user
    }
    return render(request, 'user/design.html', context)


def logout_view(request):
    """Log the user out (POST from header form) and redirect to home."""
    if request.method == 'POST':
        auth_logout(request)
    return redirect('home')


@login_required
def profile_view(request):
    """Display user profile"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    context = {
        'user': request.user,
        'profile': profile,
    }
    return render(request, 'profile.html', context)


@login_required
def edit_profile(request):
    """Edit user profile"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        # Update user basic info
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        
        if first_name:
            request.user.first_name = first_name
        if last_name:
            request.user.last_name = last_name
        if email and email != request.user.email:
            # Check if email is already taken by another user
            if User.objects.filter(email=email).exclude(id=request.user.id).exists():
                messages.error(request, 'This email is already taken by another user.')
            else:
                request.user.email = email
                request.user.username = email  # Update username to match email
        
        request.user.save()
        
        # Update profile info
        profile.bio = request.POST.get('bio', '').strip()
        profile.achievements = request.POST.get('achievements', '').strip()
        
        # Handle profile picture upload
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
        
        profile.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    context = {
        'user': request.user,
        'profile': profile,
    }
    return render(request, 'edit_profile.html', context)


@login_required
def settings_view(request):
    """Settings page for user account management"""
    if request.method == 'POST':
        # Update Account Settings
        if 'update_account' in request.POST:
            first_name = request.POST.get('first_name', '').strip()
            last_name = request.POST.get('last_name', '').strip()
            email = request.POST.get('email', '').strip().lower()
            
            if first_name:
                request.user.first_name = first_name
            if last_name:
                request.user.last_name = last_name
            if email and email != request.user.email:
                # Check if email is already taken by another user
                if User.objects.filter(email=email).exclude(id=request.user.id).exists():
                    messages.error(request, 'This email is already taken by another user.')
                else:
                    request.user.email = email
            
            request.user.save()
            messages.success(request, 'Account settings updated successfully!')
            return redirect('settings')
        
        # Change Password
        elif 'change_password' in request.POST:
            old_password = request.POST.get('old_password')
            new_password = request.POST.get('new_password')
            confirm_password = request.POST.get('confirm_password')
            
            if not request.user.check_password(old_password):
                messages.error(request, 'Current password is incorrect.')
            elif new_password != confirm_password:
                messages.error(request, 'New passwords do not match.')
            elif len(new_password) < 8:
                messages.error(request, 'Password must be at least 8 characters long.')
            else:
                request.user.set_password(new_password)
                request.user.save()
                # Re-authenticate user after password change
                from django.contrib.auth import update_session_auth_hash
                update_session_auth_hash(request, request.user)
                messages.success(request, 'Password changed successfully!')
            return redirect('settings')
        
        # Delete Account
        elif 'delete_account' in request.POST:
            # Delete user account
            request.user.delete()
            messages.success(request, 'Your account has been deleted.')
            return redirect('home')
    
    context = {
        'user': request.user,
    }
    return render(request, 'settings.html', context)


def about(request):
    """About page"""
    context = {
        'user': request.user,
    }
    return render(request, 'about.html', context)