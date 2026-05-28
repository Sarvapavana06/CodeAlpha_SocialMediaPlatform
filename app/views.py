from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Post,Comment,Profile

def home(request):
    posts=Post.objects.all().order_by('-id')
    return render(request, 'home.html',{
        'posts':posts
    })

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()
        Profile.objects.create(user=user)
        return redirect('login')
    return render(request, 'register.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')
    
def create_post(request):
    if request.method=='POST':
        image=request.FILES.get('image')
        caption=request.POST['caption']
        Post.objects.create(
            user=request.user,
            image=image,
            caption=caption
        )
        return redirect('home')
    return render(request, 'create_post.html')

def like_post(request, id):
    post = Post.objects.get(id=id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('home')

def add_comment(request, id):
    if request.method == 'POST':
        post = Post.objects.get(id=id)
        text = request.POST['text']
        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )
    return redirect('home')

def delete_comment(request, id):
    comment = Comment.objects.get(id=id)
    if request.user == comment.user:
        comment.delete()
    return redirect('home')

def follow_user(request, id):
    user_to_follow = User.objects.get(id=id)
    profile = Profile.objects.get(user=user_to_follow)
    if request.user in profile.followers.all():
        profile.followers.remove(request.user)
    else:
        profile.followers.add(request.user)
    return redirect('home')