from django.db import models

# Create your models here.

from accounts.models import User

class Food(models.Model):

    name = models.CharField(max_length=100)

    MEAL_CHOICES = (
        ("breakfast", "Breakfast"),
        ("lunch", "Lunch"),
        ("dinner", "Dinner"),
        ("snacks", "Snacks"),
    )

    meal = models.CharField(
        max_length=20,
        choices=MEAL_CHOICES,
        default= "dinner"
    )

    calories = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    protein = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    sugar = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    carbohydrates = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    fat = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    image = models.ImageField(
        upload_to='food_images/',
        null=True,
        blank=True
    )

    date = models.DateField(auto_now_add=True)

    created_at = models.DateTimeField(auto_now_add=True)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )