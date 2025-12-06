from django.urls import path
from .views import register_user, login_user, add_wallet, list_wallets, mock_event, record_event, get_demo_events

urlpatterns = [
    path('register/', register_user, name='register'),
    path('login/', login_user, name='login'),
    path('add-wallet/', add_wallet, name='add-wallet'),
    path('list-wallets/', list_wallets, name='list-wallets'),  # dashboard
    path('mock-event/', mock_event, name='mock-event'),  # NEW
    path("event/", record_event),
    path('api/events/', get_demo_events),
]
