from django.shortcuts import render


def landing_page(request):
    """ Render a landing page"""
    return render(request, "landing.html")