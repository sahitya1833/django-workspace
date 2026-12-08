from django.http import HttpResponse


def test_sos(request):
    return HttpResponse("<h1>welcome to my first sos</h1>")


# def test_sos2(request):
#     return HttpResponse("<h1> running my second sos</h1>")
#
#
# def test_sos3():
#     return None