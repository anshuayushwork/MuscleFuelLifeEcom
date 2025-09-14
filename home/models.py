from django.db import models


from django.db import models

from django.db import models

class CarouselImage(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to="carousel/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Carousel Image {self.id}"

class PromoBanner(models.Model):
    title=models.CharField(max_length=50,blank=True,null=True)
    text=models.TextField(max_length=100)
    created_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title if self.title else f"PromoBanner {self.id}"


    


class Brand(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    logo = models.ImageField(upload_to="brands/")
    # website/catogerylink = models.URLField(blank=True, null=True)  # optional (brand link)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name if self.name else f"Brand {self.id}"
