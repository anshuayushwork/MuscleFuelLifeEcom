from django.db import models
from django.utils.text import slugify
from base.models import BaseModel


class Category(BaseModel):
    category_name = models.CharField(max_length=100, unique=True)
    category_image = models.ImageField(upload_to="categories",null=True, blank=True)
    slug = models.SlugField(unique=True, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.category_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.category_name


# class SizeVariant(BaseModel):
#     size_name = models.CharField(max_length=100, unique=True)
#     def __str__(self): return self.size_name



class Product(BaseModel):
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    product_description = models.TextField()
    slug = models.SlugField(unique=True, null=True, blank=True)

    base_price = models.IntegerField(null=True, blank=True, help_text="Reference/base price, not used for checkout")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.product_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.product_name




class FlavourVariant(BaseModel):
    product = models.ForeignKey(Product, null=True, on_delete=models.CASCADE, related_name="flavour_variants")
    flavour_name = models.CharField(max_length=100, unique=True)
    def __str__(self): return self.flavour_name


class SizeVariant(BaseModel):
    product = models.ForeignKey(Product, null=True, on_delete=models.CASCADE, related_name="variants")
    size = models.CharField(max_length=100,null=True, blank=True)
    

    price = models.IntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=50, unique=True, db_index=True, null=True)

    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    discount_price = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = ("product", "size")  # prevents duplicate combos
        indexes = [
            models.Index(fields=["product", "size"]),
        ]

    def save(self, *args, **kwargs):
        if self.discount_percentage and not self.discount_price:
            self.discount_price = int(self.price - (self.price * (self.discount_percentage / 100)))
        elif self.discount_price and not self.discount_percentage:
            self.discount_percentage = round(((self.price - self.discount_price) / self.price) * 100, 2)
        elif not self.discount_price and not self.discount_percentage:
            self.discount_price = self.price
            self.discount_percentage = 0
        super().save(*args, **kwargs)

    def __str__(self):
        parts = [self.product.product_name]
        if self.size: parts.append(self.size.size_name)

        return " - ".join(parts)


class ProductImage(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="product_images")
    image = models.ImageField(upload_to="products")


class Coupon(BaseModel):
    coupon_code = models.CharField(max_length=20, unique=True, db_index=True)
    is_expired = models.BooleanField(default=False)
    discount_price = models.IntegerField(default=100)
    minimum_amount = models.IntegerField(default=500)

    def __str__(self):
        return self.coupon_code





