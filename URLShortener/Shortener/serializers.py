from django.db import IntegrityError, transaction
from .models import URL
from rest_framework import serializers
from .services import generate_short_code
from django.shortcuts import get_object_or_404

MAX_ATTEMPTS = 10
class UniqueOriginalURLValidator:
    requires_context = True

    def __call__(self, value, serializer_field):
        instance = getattr(serializer_field.parent, "instance", None)
        qs = URL.objects.filter(original_url=value)
        if instance is not None:
            qs = qs.exclude(pk=instance.pk)
        existing = qs.first()
        if existing:
            raise serializers.ValidationError({
                "detail": "This original URL is already in use.",
                "short_url": existing.short_url,
            })

class URLSerializer(serializers.Serializer):
    original_url = serializers.URLField(max_length=2048, validators=[UniqueOriginalURLValidator()])
    short_url = serializers.CharField(max_length=10, read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    access_cnt = serializers.IntegerField(read_only=True)

    def create(self, validated_data):
        if validated_data.get("short_url"):
            raise serializers.ValidationError({"short_url": "This field is read-only."})
        for _ in range(MAX_ATTEMPTS):
            validated_data["short_url"] = generate_short_code()
            try:
                with transaction.atomic():
                    return URL.objects.create(**validated_data)
            except IntegrityError:
                continue
        raise serializers.ValidationError({"short_url": "Could not generate a unique short URL after multiple attempts."})

    def update(self, instance, validated_data):
        instance.original_url = validated_data.get('original_url', instance.original_url)
        try:
            with transaction.atomic():
                instance.save(update_fields=["original_url"])
        except IntegrityError:
            existing = URL.objects.filter(original_url=instance.original_url).first()
            if existing and existing.pk != instance.pk:
                raise serializers.ValidationError({
                    "original_url": {
                        "detail": "This original URL is already in use.",
                        "short_url": existing.short_url if existing else None,
                    }
                })
        instance.save()
        return instance