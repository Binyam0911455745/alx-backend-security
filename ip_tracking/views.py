from django.shortcuts import render
from django.http import HttpResponse
# from ratelimit.decorators import ratelimit

# Rate limit for anonymous users: 5 requests per minute
# @ratelimit(key='ip', rate='5/m', block=True)
def sensitive_data_anonymous(request):
    return HttpResponse("This is sensitive data for anonymous users. Rate limited to 5/min.")

# Rate limit for authenticated users: 10 requests per minute
# @ratelimit(key='user', rate='10/m', block=True)
def sensitive_data_authenticated(request):
    return HttpResponse("This is sensitive data for authenticated users. Rate limited to 10/min.")
