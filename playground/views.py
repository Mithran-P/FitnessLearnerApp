# playground/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout
from .models import Post, Comment
from .forms import PostForm, CommentForm

def homepage(request):
    """
    Renders the homepage, displaying the most recent 5 posts.
    """
    all_posts = Post.objects.order_by('-created_at')[:5]
    context = {
        'posts': all_posts,
        'page_title': 'Welcome to the FITNESS Learner!!!',
        'welcome_message': 'Your journey to a healthier lifestyle starts here!'
    }
    return render(request, 'homepage.html', context)

def community_forum(request):
    """
    Handles the community forum page, displaying all posts and allowing
    authenticated users to create new posts.
    """
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            # Assign the author if the user is authenticated, otherwise set to None
            new_post.author = request.user if request.user.is_authenticated else None
            new_post.save()
            messages.success(request, "Your post has been created!")
            return redirect('playground:community_forum')
        else:
            messages.error(request, "Error creating post. Please check your input.")
    else:
        form = PostForm()
    all_posts = Post.objects.order_by('-created_at') # Order posts by creation date, newest first
    context = {
        'posts': all_posts,
        'page_title': 'Fitness Community Forum',
        'form': form,
    }
    return render(request, 'community_forum.html', context)

@login_required
def post_detail(request, pk):
    """
    Displays a single post's details and its comments.
    Allows authenticated users to add new comments.
    """
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.order_by('created_at') 

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.author = request.user 
            new_comment.save()
            messages.success(request, "Your comment has been added!")
            return redirect('playground:post_detail', pk=post.pk)
        else:
            messages.error(request, "Error adding comment. Please check your input.")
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
    """
    Allows the author of a post to edit its title and content.
    Requires user to be logged in and to be the post's author.
    """
    post = get_object_or_404(Post, pk=pk)
    # Check if the logged-in user is the author of the post
    if post.author != request.user:
        messages.warning(request, "You do not have permission to edit this post.")
        return redirect('playground:post_detail', pk=post.pk)
    
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully!")
            return redirect('playground:post_detail', pk=post.pk)
        else:
            messages.error(request, "Error updating post. Please check your input.")
    else:
        form = PostForm(instance=post) # Pre-populate the form with existing post data
    
    context = {
        'form': form,
        'post': post,
        'page_title': f'Edit Post: {post.title}'
    }
    return render(request, 'post_edit.html', context)

@login_required
def post_delete(request, pk):
    """
    Allows the author of a post to delete it.
    Requires user to be logged in and to be the post's author.
    Handles deletion only via POST request.
    """
    post = get_object_or_404(Post, pk=pk)
    # Check if the logged-in user is the author of the post
    if post.author != request.user:
        messages.error(request, "You do not have permission to delete this post.")
        return redirect('playground:post_detail', pk=post.pk)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, "Your post was successfully deleted.")
        return redirect('playground:community_forum')
    
    # If a GET request is made to this URL (e.g., direct access), redirect back
    messages.info(request, "Deletion requires a POST request.")
    return redirect('playground:post_detail', pk=post.pk)

def register_view(request):
    """
    Handles user registration.
    Allows new users to create an account and automatically logs them in.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user) # Log the user in immediately after registration
            messages.success(request, 'Registration successful! You are now logged in.')
            return redirect('playground:community_forum') # Redirect to forum after successful registration
        else:
            # Display form errors if validation fails
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"Error in {field}: {error}")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form, 'page_title': 'Register'})

def logout_view(request):
    """
    Handles user logout.
    Requires a POST request to log out the user.
    """
    if request.method == 'POST':
        auth_logout(request)
        messages.info(request, "You have been logged out.")
        return redirect('playground:homepage') # Redirect to the homepage after logout
    # If accessed via GET (which it shouldn't be with the form), just redirect
    return redirect('playground:homepage')

def create_post_view( request ): 
    if request.method == 'POST': 
        form = PostForm(request.POST)
        if form.is_valid(): 
            post=form.save(commit=False)
            post.author = request.user 
            post.save() 
            return redirect('playground')