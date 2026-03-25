from django.contrib import admin
from .models import ImageFields


@admin.register(ImageFields)
class ImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'date_uploaded', 'last_modified')
    search_fields = ('title',)
    ordering = ('-date_uploaded',)