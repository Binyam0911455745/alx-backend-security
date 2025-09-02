from django.urls import path
from . import views

urlpatterns = [
    path('anonymous-data/', views.sensitive_data_anonymous, name='anonymous_data'),
    path('authenticated-data/', views.sensitive_data_authenticated, name='authenticated_data'),
]