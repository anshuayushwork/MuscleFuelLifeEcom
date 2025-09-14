from django.db import models
from base.models import BaseModel
from django.contrib.auth.models import User
import uuid
from products.models import Coupon


from products.models import Product,FlavourVariant,SizeVariant


class Cart(BaseModel):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="carts")
    coupon=models.ForeignKey(Coupon,on_delete=models.CASCADE,null=True,blank=True)
    is_paid=models.BooleanField(default=False)
    razor_pay_order_id=models.CharField(max_length=100,null=True ,blank=True)
    razor_pay_payment_id=models.CharField(max_length=100,null=True ,blank=True)
    razor_pay_signature=models.CharField(max_length=100,null=True ,blank=True)
    
    

    def get_cart_total(self):
        cart_items=self.cart_items.all()
        price=[]
        for cart_item in cart_items:
            price.append(cart_item.product.discount_price *cart_item.quantity)
            if cart_item.flavour_variant:
              price.append(cart_item.flavour_variant.price *cart_item.quantity)
            if cart_item.size_variant:
              price.append(cart_item.size_variant.price *cart_item.quantity)
   
        return sum(price) 
    #change .price to chnaged to discounted_price
    def get_cart_final_total(self):
        cart_items=self.cart_items.all()
        price=[]
        for cart_item in cart_items:
            price.append(cart_item.product.discount_price *cart_item.quantity)
            if cart_item.flavour_variant:
              price.append(cart_item.flavour_variant.price *cart_item.quantity)
            if cart_item.size_variant:
              price.append(cart_item.size_variant.price *cart_item.quantity)

        if self.coupon:

            if self.coupon.minimum_amount < sum(price):
                return sum(price) - self.coupon.discount_price 
            
   
        return sum(price)
   
            
        
            
class CartItems(BaseModel):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="cart_items")
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True,blank=True)
    flavour_variant=models.ForeignKey(FlavourVariant,on_delete=models.SET_NULL,null=True,blank=True)
    size_variant=models.ForeignKey(SizeVariant,on_delete=models.SET_NULL,null=True,blank=True)
    quantity = models.PositiveIntegerField(default=1)   

    def get_product_price(self):
        price=[self.product.price]
        
        if self.flavour_variant:
            flavour_variant_price=self.flavour_variant.price
            price.append(flavour_variant_price)
        if self.size_variant:
            size_variant_price=self.size_variant.price
            price.append(size_variant_price)
       
        return sum(price) * self.quantity 
            

    


