from django.db import models
from django.contrib.auth.models import User
from order.models import Order





class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    address_line = models.TextField()
    postal_code = models.CharField(max_length=20)
    city = models.CharField(max_length=50)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.full_name} - {self.city}"




class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50)  # مثل کارت، درگاه زرین‌پال، ...
    paid_at = models.DateTimeField(auto_now_add=True)
    is_successful = models.BooleanField(default=False)
    tracking_code = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id}"
