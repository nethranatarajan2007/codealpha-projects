from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from .forms import RegisterForm
from .models import Post
from .forms import PostForm
from .models import Post, Like
from django.shortcuts import get_object_or_404
from .models import Post, Like, Comment
from .forms import PostForm, CommentForm


def home(request):

    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()

            return redirect('home')

    else:
        form = PostForm()

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'form': form,
        'posts': posts
    })


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')

def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    existing_like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if existing_like.exists():
        existing_like.delete()
    else:
        Like.objects.create(
            user=request.user,
            post=post
        )

    return redirect('home')

def add_comment(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == 'POST':

        text = request.POST.get('text')

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return redirect('home')