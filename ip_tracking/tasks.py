from celery import shared_task
from django.db.models import Count
from datetime import timedelta
from django.utils import timezone
from .models import RequestLog, SuspiciousIP

@shared_task
def detect_suspicious_ips():
    """
    Detects and flags suspicious IP addresses based on request logs.
    """
    end_time = timezone.now()
    start_time = end_time - timedelta(hours=1)

    # Anomaly 1: High request count (more than 100 requests in the last hour)
    high_traffic_ips = RequestLog.objects.filter(
        timestamp__range=(start_time, end_time)
    ).values('ip_address').annotate(
        request_count=Count('ip_address')
    ).filter(request_count__gt=100)

    for ip in high_traffic_ips:
        SuspiciousIP.objects.get_or_create(
            ip_address=ip['ip_address'],
            defaults={'reason': 'Excessive requests'}
        )

    # Anomaly 2: Accessing sensitive paths
    sensitive_paths = ['/admin/', '/login/'] # Add more paths as needed
    sensitive_path_ips = RequestLog.objects.filter(
        path__in=sensitive_paths,
        timestamp__range=(start_time, end_time)
    ).values('ip_address').distinct()

    for ip in sensitive_path_ips:
        SuspiciousIP.objects.get_or_create(
            ip_address=ip['ip_address'],
            defaults={'reason': f"Access to sensitive path"}
        )

    return "Suspicious IP detection task completed."