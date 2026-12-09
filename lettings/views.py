"""Views of the lettings app: list and detail of lettings."""

from django.shortcuts import get_object_or_404, render

from .models import Letting


def index(request):
    """
    Display the list of all lettings.

    Parameters:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered list of lettings.
    """
    lettings_list = Letting.objects.all()
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """
    Display the details of a letting and its address.

    Parameters:
        request (HttpRequest): The HTTP request.
        letting_id (int): Identifier of the letting to display.

    Returns:
        HttpResponse: The rendered letting detail page.

    Raises:
        Http404: If no letting matches letting_id.
    """
    letting = get_object_or_404(Letting, id=letting_id)
    context = {
        'title': letting.title,
        'address': letting.address,
    }
    return render(request, 'lettings/letting.html', context)
