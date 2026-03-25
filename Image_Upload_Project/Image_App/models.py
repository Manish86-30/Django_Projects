from django.db import models

# Create your models here.


class ImageFields(models.Model):
    image = models.ImageField(upload_to="myimage/%Y/%m/%d/", help_text="Upload your image here")
    title = models.CharField(max_length=200, blank=True, null=True)
    date_uploaded = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title if self.title else f"Image uploaded on {self.date_uploaded.strftime('%Y-%m-%d %H:%M:%S')}"

    class Meta:
        ordering = ['-date_uploaded']
