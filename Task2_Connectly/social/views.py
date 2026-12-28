from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile, Post, Comment, Like, Follow
from django.shortcuts import render, redirect, get_object_or_404


def home(request):
    posts = Post.objects.all().order_by('-created_at')
    liked_posts = []

    if request.user.is_authenticated:
        liked_posts = Like.objects.filter(
            user=request.user
        ).values_list('post_id', flat=True)

    return render(request, 'social/home.html', {
        'posts': posts,
        'liked_posts': liked_posts
    })


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'social/signup.html', {'form': form})


@login_required
def create_post(request):
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        image = request.FILES.get('image')

        if content or image:
            Post.objects.create(
                user=request.user,
                content=content,
                image=image
            )

    return redirect('home')


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    if request.method == 'POST':
        post.delete()
    return redirect('home')


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            Comment.objects.create(
                post=post,
                user=request.user,
                content=content
            )

    return redirect('home')


@login_required
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        like, created = Like.objects.get_or_create(
            post=post, user=request.user
        )
        if not created:
            like.delete()

    return redirect('home')


@login_required
def profile(request, username):
    person = get_object_or_404(User, username=username)
    person_profile, _ = Profile.objects.get_or_create(user=person)
    posts = Post.objects.filter(user=person).order_by('-created_at')

    is_following = Follow.objects.filter(
        follower=request.user, following=person
    ).exists()

    return render(request, 'social/profile.html', {
        'person': person,
        'person_profile': person_profile,
        'posts': posts,
        'is_following': is_following
    })


@login_required
def toggle_follow(request, username):
    person = get_object_or_404(User, username=username)

    if request.method == 'POST' and person != request.user:
        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=person
        )
        if not created:
            follow.delete()

    return redirect('profile', username=username)
@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        bio = request.POST.get('bio', '').strip()

        if not username:
            messages.error(request, "Username cannot be empty.")

        elif User.objects.exclude(
            pk=request.user.pk
        ).filter(username=username).exists():
            messages.error(request, "Username already exists.")

        else:
            request.user.username = username
            request.user.save()

            profile.bio = bio
            if request.FILES.get('profile_picture'):
                profile.profile_picture = request.FILES['profile_picture']

            profile.save()

            messages.success(request, "Profile updated successfully!")
            return redirect('profile', username=request.user.username)

    return render(request, 'social/edit_profile.html', {
        'profile': profile
    })
def explore(request):
    query = request.GET.get('q', '').strip()

    users = User.objects.exclude(
        id=request.user.id
    ) if request.user.is_authenticated else User.objects.all()

    if query:
        users = users.filter(username__icontains=query)

    return render(request, 'social/explore.html', {
        'users': users,
        'query': query
    })
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)

    if request.method == 'POST':
        content = request.POST.get('content', '').strip()

        if content or post.image:
            post.content = content

            if request.FILES.get('image'):
                post.image = request.FILES['image']

            post.save()
            messages.success(request, "Post updated successfully!")
            return redirect('home')

        messages.error(request, "A post must contain text or an image.")

    return render(request, 'social/edit_post.html', {
        'post': post
    })