from django.shortcuts import render, redirect
from .models import Profile, Post
from .forms import ProfileImagesForm


def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        full_name='Facebook User',
        defaults={'bio': 'Add a short bio'},
    )
    if created:
        Post.objects.create(
            profile=profile,
            content='Welcome to my profile!',
        )

    if request.method == 'POST':
        form = ProfileImagesForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileImagesForm(instance=profile)

    return render(request, 'profiles/profile.html', {
        'profile': profile,
        'posts': profile.posts.all(),
        'form': form,
    })
