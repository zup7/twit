from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, TweetForm
from .models import Tweet

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()

    return render(request, 'twit/register.html', {'form': form})

@login_required
def tweet_post(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('home')
    else:
        form = TweetForm()

    return render(request, 'twit/tweet_post.html', {'form': form})

def home(request):
    tweets = Tweet.objects.all().order_by('-created_at')
    return render(request, 'twit/home.html', {'tweets': tweets})