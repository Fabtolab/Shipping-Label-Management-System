from django.db import models


class ShippingLabel(models.Model):
    order_number = models.CharField(max_length=50)
    awb_number = models.CharField(max_length=100)

    customer_name = models.CharField(max_length=255)
    address = models.TextField()
    city = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_number} - {self.awb_number}"