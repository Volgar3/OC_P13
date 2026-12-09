"""Views of the oc_lettings_site package: home page."""

from django.shortcuts import render


def index(request):
    """
    Display the home page of the website.

    Parameters:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered home page.
    """
    return render(request, 'index.html')
