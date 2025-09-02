import requests
from django.http import HttpResponseForbidden
from django.core.cache import cache
from .models import RequestLog, BlockedIP

def get_geolocation_data(ip_address):
    """Fetches and caches geolocation data for an IP address."""
    cached_data = cache.get(f'geolocation:{ip_address}')
    if cached_data:
        return cached_data

    url = f"https://ipinfo.io/{ip_address}/json"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        country = data.get('country', 'Unknown')
        city = data.get('city', 'Unknown')

        geolocation = {'country': country, 'city': city}
        cache.set(f'geolocation:{ip_address}', geolocation, 86400) # Cache for 24 hours
        return geolocation
    except requests.exceptions.RequestException:
        return {'country': 'Unknown', 'city': 'Unknown'}

class IPTrackingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip = request.META.get('REMOTE_ADDR')

        if ip and BlockedIP.objects.filter(ip_address=ip).exists():
            return HttpResponseForbidden("You have been blocked from accessing this site.")

        if ip:
            geolocation_data = get_geolocation_data(ip)
            RequestLog.objects.create(
                ip_address=ip,
                path=request.path,
                country=geolocation_data.get('country'),
                city=geolocation_data.get('city')
            )

        response = self.get_response(request)
        return response