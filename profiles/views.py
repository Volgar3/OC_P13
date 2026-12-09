"""Views of the profiles app: list and detail of user profiles."""

from django.shortcuts import get_object_or_404, render

from .models import Profile


def index(request):
    """
    Display the list of all profiles.

    Parameters:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered list of profiles.
    """
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


def profile(request, username):
    """
    Display the details of a user's profile.

    Parameters:
        request (HttpRequest): The HTTP request.
        username (str): Username of the user whose profile is displayed.

    Returns:
        HttpResponse: The rendered profile detail page.

    Raises:
        Http404: If no profile matches username.
    """
    profile = get_object_or_404(Profile, user__username=username)
    context = {'profile': profile}
    return render(request, 'profiles/profile.html', context)
