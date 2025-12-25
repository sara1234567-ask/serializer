from django.db import models
from django.core.exceptions import ValidationError

# Валидатор
def positive_or_zero(value):
    if value < 0:
        raise ValidationError(f'{value} is not positive or zero')

class IceCream(models.Model):
    name = models.CharField(max_length=50)
    flavor = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2, validators=[positive_or_zero])
    quantity = models.IntegerField(default=0, validators=[positive_or_zero])  # новое поле для количества

    def __str__(self):
        return f"{self.id} - {self.name} ({self.flavor})"


    def total_price(self):
        return self.price * self.quantity

class Kiosk(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    ice_creams = models.ManyToManyField(IceCream, related_name='kiosks')

    def __str__(self):
        return f"{self.id} - {self.name}"

class Parent(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(validators=[positive_or_zero])

    def __str__(self):
        return f"{self.id} - {self.name}"

class Child(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(validators=[positive_or_zero])
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='children')

    def __str__(self):
        return f"{self.id} - {self.name}"

