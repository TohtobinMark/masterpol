import math
from django.db import models
from decimal import Decimal
from django.db.models import ForeignKey, Sum

class Material_type(models.Model):
    type = models.CharField(max_length=100)
    percent_broke = models.DecimalField(decimal_places=2, max_digits=100)

class Product_type(models.Model):
    type = models.CharField(max_length=100)
    rate= models.DecimalField(decimal_places=2, max_digits=100)

class Products(models.Model):
    type_product = ForeignKey(Product_type, on_delete=models.CASCADE)
    type_material = ForeignKey(Material_type, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    article = models.IntegerField()
    min_price = models.DecimalField(decimal_places=2, max_digits=100)

class Address(models.Model):
    index = models.IntegerField()
    region = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    home = models.IntegerField()

class Partners(models.Model):
    type = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    mail = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    address = ForeignKey(Address, on_delete=models.CASCADE)
    inn = models.CharField(max_length=100)
    rating = models.IntegerField()
    def discount(self):
        aggregation = self.sales.aggregate(total_sum=Sum('amount_product'))
        total_sum = aggregation.get('total_sum')
        if total_sum < 10000:
            return 0
        elif 10000 <= total_sum < 50000:
            return 5
        elif 50000 <= total_sum < 300000:
            return 10
        elif total_sum >= 300000:
            return 15

class Partners_Products(models.Model):
    product = ForeignKey(Products, on_delete=models.CASCADE)
    partner = ForeignKey(Partners, on_delete=models.CASCADE, related_name='sales')
    amount_product = models.IntegerField()
    date_sale = models.DateTimeField(auto_now_add=True)

    @staticmethod
    def calculate_material_needed(
            product_type_id: int,
            material_type_id: int,
            quantity_produced: int,
            parameter1: float,
            parameter2: float
    ) -> int:
        if quantity_produced <= 0 or parameter1 <= 0 or parameter2 <= 0:
            return -1
        try:
            product_type = Product_type.objects.get(id=product_type_id)
            material_type = Material_type.objects.get(id=material_type_id)
        except (Product_type.DoesNotExist, Material_type.DoesNotExist, ValueError):
            return -1
        p1 = Decimal(str(parameter1))
        p2 = Decimal(str(parameter2))
        rate = product_type.rate
        broke_percent = material_type.percent_broke
        # Расчет базового количества материала на одну единицу продукции
        material_per_unit = p1 * p2 * rate
        # Расчет общего базового количества материала
        total_material_base = material_per_unit * Decimal(quantity_produced)
        # Коэффициент увеличения из-за брака
        broke_multiplier = Decimal(1) / (Decimal(1) - (broke_percent / Decimal(100)))
        # Общее количество материала с учетом брака
        total_material_needed_decimal = total_material_base * broke_multiplier
        # Возвращаем целое число
        return int(math.ceil(total_material_needed_decimal))
