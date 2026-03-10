from django.http import HttpResponse


def login(request):
    return HttpResponse("OK")


def register(request):
    return HttpResponse("OK")


def fargot_password(request):
    return HttpResponse("OK")
