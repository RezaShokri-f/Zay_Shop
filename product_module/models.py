from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class Category(models.Model):

    title = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.title


class Brand(models.Model):

    title = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.title


class Product(models.Model):

    title = models.CharField(max_length=300)

    price = models.PositiveIntegerField()

    img = models.ImageField(
        upload_to='products/',
        null=True,
        blank=True
    )
    size = models.CharField(
        max_length=10,
        blank=True,
        null=True
    )

    rating = models.IntegerField(
        default=1,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    short_description = models.CharField(max_length=300)

    is_active = models.BooleanField(default=True,null=True,blank=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        null=True,
        blank=True,
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )

    def __str__(self):
        return self.title