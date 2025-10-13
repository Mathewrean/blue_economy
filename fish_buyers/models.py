from django.db import models
from django.conf import settings
from django.urls import reverse
from decimal import Decimal


class Purchase(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='purchases')
    catch = models.ForeignKey('fishing.Catch', on_delete=models.CASCADE, related_name='purchases')
    quantity = models.DecimalField(max_digits=8, decimal_places=2, help_text="Quantity in kg")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Purchase by {self.buyer.username} for {self.catch.fish_type}"

    def get_absolute_url(self):
        return reverse('fish_buyers:purchase_detail', kwargs={'purchase_id': self.pk})

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Purchase'
        verbose_name_plural = 'Purchases'


class Bid(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('expired', 'Expired'),
    ]

    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bids')
    catch = models.ForeignKey('fishing.Catch', on_delete=models.CASCADE, related_name='bids')
    bid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.DecimalField(max_digits=8, decimal_places=2, help_text="Quantity in kg")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Bid by {self.buyer.username} on {self.catch.fish_type} - ${self.bid_amount}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Bid'
        verbose_name_plural = 'Bids'


class FishRequest(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('fulfilled', 'Fulfilled'),
        ('closed', 'Closed'),
    ]

    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='fish_requests')
    fish_type = models.CharField(max_length=50)
    quantity = models.DecimalField(max_digits=8, decimal_places=2, help_text="Quantity in kg")
    max_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    location = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Request by {self.requester.username} for {self.fish_type}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Fish Request'
        verbose_name_plural = 'Fish Requests'
