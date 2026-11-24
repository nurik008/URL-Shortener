from .models import URL
from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .services import URLgenerator

class URLSerializer(serializers.Serializer):
    original_url = serializers.URLField(max_length=2048, validators=[UniqueValidator(queryset=URL.objects.all())])
    short_url = serializers.CharField(max_length=10, validators=[UniqueValidator(queryset=URL.objects.all())], required=False)
    created_at = serializers.DateTimeField(read_only=True)
    access_cnt = serializers.IntegerField(read_only=True)

    def create(self, validated_data):
        validated_data["short_url"] = URLgenerator()
        return URL.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.original_url = validated_data.get('original_url', instance.original_url)
        instance.short_url = validated_data.get('short_url', instance.short_url) 
        instance.save()
        return instance