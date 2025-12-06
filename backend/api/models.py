from django.db import models
from django.contrib.auth.models import User


class DemoEvent(models.Model):
    event_name = models.CharField(max_length=100)
    wallet = models.CharField(max_length=42)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField()

    def __str__(self):
        return f"{self.event_name} - {self.wallet}"
    
class APIKey(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="api_key")
    key = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} API Key"



class BlockchainEvent(models.Model):
    event_name = models.CharField(max_length=200)
    tx_hash = models.CharField(max_length=200)
    block_number = models.IntegerField()
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    
class SmartAlert(models.Model):
    ALERT_TYPES = (
        ("whale", "Whale Wallet Movement"),
        ("token_buy", "Token Buy Alert"),
        ("token_sell", "Token Sell Alert"),
        ("price_drop", "Price Drop Alert"),
        ("price_rise", "Price Rise Alert"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    alert_type = models.CharField(max_length=50, choices=ALERT_TYPES)
    token = models.CharField(max_length=50, blank=True, null=True)
    threshold = models.FloatField(blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.alert_type} for {self.user.username}"


class EventLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=100)
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Event {self.event_type} ({self.user.username})"


class RewardedWallet(models.Model):
    wallet_address = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=20, decimal_places=8)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.wallet_address} - {self.amount}"
