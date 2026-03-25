from rest_framework import serializers

from customers.models import Customer


class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        # ou poderia ser uma lista com os campos que eu quero
        fields = '__all__'
