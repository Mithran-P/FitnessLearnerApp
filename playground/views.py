# playground/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout # Import logout

from .models import Post, Comment
from .forms import PostForm, CommentForm

def homepage(request):
    all_posts = Post.objects.order_by('-created_at')[:5]
    context = {
        'posts': all_posts,
        'page_title': 'Welcome to the FITNESS Learner!!!',
        'welcome_message': 'Your journey to a healthier lifestyle starts here!'
    }
    return render(request, 'homepage.html', context)

def community_forum(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.author = request.user if request.user.is_authenticated else None
            new_post.save()
            return redirect('playground:community_forum')
    else:
        form = PostForm()
    all_posts = Post.objects.order_by('-created_at')
    context = {
        'posts': all_posts,
        'page_title': 'Fitness Community Forum',
        'form': form,
    }
    return render(request, 'community_forum.html', context)

@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.order_by('created_at')

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.author = request.user
            new_comment.save()
            return redirect('playground:post_detail', pk=post.pk)
    else:
        comment_form = CommentForm()

    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'page_title': post.title,
    }
    return render(request, 'post_detail.html', context)

@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        return redirect('playground:post_detail', pk=post.pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('playground:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    context = {
        'form': form,
        'post': post,
        'page_title': f'Edit Post: {post.title}'
    }
    return render(request, 'post_edit.html', context)

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Registration successful! You are now logged in.')
            return redirect('playground:community_forum')
        else:
            pass
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form, 'page_title': 'Register'})

# New Logout View
def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
        messages.info(request, "You have been logged out.")
        return redirect('playground:homepage') # Redirect to the homepage after logout
    return redirect('playground:homepage') # Redirect if accessed via GET (shouldn't happen with the form)
