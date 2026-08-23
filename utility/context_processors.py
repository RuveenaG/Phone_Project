from store.models import Profile
from django.templatetags.static import static


def _default_profile_image():
    return static('assets/image.avif')


def user_profile_image(request):
    if request.user.is_anonymous:
        return {'user_profile_image': _default_profile_image()}
    else:
        try:
            profile_image = Profile.objects.get(user=request.user).image.url
            return {'user_profile_image': profile_image}
        except (Profile.DoesNotExist, ValueError):
            return {'user_profile_image': _default_profile_image()}