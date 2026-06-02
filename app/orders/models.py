from django.db import models  # Import Django's database ORM

class Order(models.Model):
    # Each field is a column in the database

    customer_name = models.CharField(max_length=100)  # Customer's name
    item = models.CharField(max_length=100)           # Food item ordered
    price = models.DecimalField(max_digits=8, decimal_places=2)  # Price
    created_at = models.DateTimeField(auto_now_add=True)  # Timestamp when order is created

    def __str__(self):
        return f"{self.customer_name} ordered {self.item}"