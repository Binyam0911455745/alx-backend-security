from django.core.management.base import BaseCommand, CommandError
from ip_tracking.models import BlockedIP

class Command(BaseCommand):
    help = 'Blocks an IP address from accessing the site'

    def add_arguments(self, parser):
        parser.add_argument('ip_address', type=str, help='The IP address to block')
        parser.add_argument('--reason', type=str, default='', help='Reason for blocking')

    def handle(self, *args, **options):
        ip_address = options['ip_address']
        reason = options['reason']

        if not ip_address:
            raise CommandError("You must provide an IP address.")

        try:
            BlockedIP.objects.create(ip_address=ip_address, reason=reason)
            self.stdout.write(self.style.SUCCESS(f"Successfully blocked IP: {ip_address}"))
        except Exception as e:
            raise CommandError(f"Error blocking IP: {e}")