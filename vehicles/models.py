from django.db import models
from customers.models import Customer


class VehicleType(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='Nome',
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Descrição',
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Criado em',
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Atualizado em',
    )

    class Meta:
        verbose_name = 'Tipo de veículo'
        verbose_name_plural = 'Tipos de veículos'

    def __str__(self):
        return self.name


class VehicleBrand(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='Nome',
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Descrição',
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Criado em',
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Atualizado em',
    )

    class Meta:
        verbose_name = 'Marca de veículo'
        verbose_name_plural = 'Marcas de veículos'

    def __str__(self):
        return self.name


class Vehicle(models.Model):
    vehicle_type = models.ForeignKey(
        VehicleType,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name='vehicles',
        verbose_name='Tipo do veículo',
    )

    vehicle_brand = models.ForeignKey(
        VehicleBrand,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name='vehicles',
        verbose_name='Marca do veículo',
    )

    owner = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name='vehicles',
        verbose_name='Proprietário',
    )

    license_plate = models.CharField(
        max_length=10,
        unique=True,
        verbose_name='Placa',
    )

    color = models.CharField(
        max_length=25,
        blank=True,
        null=True,
        verbose_name='Cor',
    )

    model = models.CharField(
        max_length=25,
        blank=True,
        null=True,
        verbose_name='Modelo',
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Criado em',
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Atualizado em',
    )

    class Meta:
        verbose_name = 'Veículo'
        verbose_name_plural = 'Veículos'

    def __str__(self):
        return f'{self.license_plate} - {self.model} - {self.color} - {self.vehicle_brand}'
