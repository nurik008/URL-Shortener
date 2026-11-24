from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.views import APIView
from .serializers import URLSerializer
from .models import URL
from rest_framework.response import Response

class URLview(APIView):
    def post(self, request, *args, **kwargs):
        serializer = URLSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def _get_short_url(self, request, short_url):
        short_url = short_url or request.data.get("short_url") or request.query_params.get("short_url")
        if not short_url:
            raise ValidationError({"short_url": "This field is required."})
        return short_url

    def get(self, request, short_url=None):
        short_url = self._get_short_url(request, short_url)
        instance = get_object_or_404(URL, short_url=short_url)
        instance.access_cnt += 1
        instance.save(update_fields=["access_cnt"])
        return Response({
            "original_url": instance.original_url,
            "short_url": instance.short_url,
            "access_cnt": instance.access_cnt,
            "created_at": instance.created_at,
        })

    def put(self, request, short_url=None):
        short_url = self._get_short_url(request, short_url)
        instance = get_object_or_404(URL, short_url=short_url)
        serializer = URLSerializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, short_url=None):
        short_url = self._get_short_url(request, short_url)
        instance = get_object_or_404(URL, short_url=short_url)
        serializer = URLSerializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, short_url=None):
        short_url = self._get_short_url(request, short_url)
        instance = get_object_or_404(URL, short_url=short_url)
        instance.delete()
        return Response({"message": "URL deleted successfully."})