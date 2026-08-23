from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from store.models import Profile


@login_required
def userprofile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, 'utility/userprofile.html', {'profile': profile})
