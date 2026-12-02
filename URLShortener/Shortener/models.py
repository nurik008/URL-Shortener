from django.db import models

class URL(models.Model):
    original_url = models.URLField(max_length=2048, unique=True)
    short_url = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    access_cnt = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-access_cnt']
        indexes = [
            models.Index(fields=["-access_cnt"]),
        ]
    
    def __str__(self):
        return f"{self.short_url} is a shortened version of {self.original_url}"