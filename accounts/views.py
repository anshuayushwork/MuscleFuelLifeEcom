from django.shortcuts import render, redirect
from accounts.models import Cart,CartItems
from django.http import HttpResponseRedirect,HttpResponse
from products.models import Product,SizeVariant
from products.models import *
from django.contrib import messages
from products.models import Coupon

import razorpay
from django.conf import settings

def add_to_cart(request, uid):
    variant = request.POST.get('variant')  
    flavour = request.POST.get('flavour')   
    quantity = int(request.POST.get('quantity', 1))
    
    product = Product.objects.get(uid=uid)
    user = request.user
    
    cart, created = Cart.objects.get_or_create(user=user, is_paid=False)
    
    size_variant = None
    flavour_variant = None

    if variant:
        try:
            size_variant = SizeVariant.objects.get(size_name=variant)
        except SizeVariant.DoesNotExist:
            pass

    if flavour:
        try:
            flavour_variant = FlavourVariant.objects.get(flavour_name=flavour)
        except FlavourVariant.DoesNotExist:
            pass

    

    
    cart_item = CartItems.objects.filter(
        cart=cart,
        product=product,
        size_variant=size_variant,
        flavour_variant=flavour_variant
    ).first()

    if cart_item:
        
        cart_item.quantity += quantity
        cart_item.save()
    else:
        
        cart_item = CartItems.objects.create(
            cart=cart,
            product=product,
            size_variant=size_variant,
            flavour_variant=flavour_variant,
            quantity=quantity  
        )
    
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

def remove_cart(request,cart_item_uid):
    try:

        cart_item=CartItems.objects.get(uid=cart_item_uid)
        cart_item.delete()
        
        
    except Exception as e:
         print(e)


    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
     

def cart(request):
    cart_obj=None
    try:

       cart_obj=Cart.objects.get(is_paid=False,user=request.user)
     
    except Exception as e:
         print(e)

    if request.method=="POST":
          
          coupon= request.POST.get('coupon')
          coupon_obj =Coupon.objects.filter(coupon_code__icontains=coupon)


          if not coupon_obj.exists():
               messages.warning(request,'Invalid Coupon')
               return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
          

          if cart_obj.coupon:
               messages.warning(request,'Coupn already exists')
               return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
          
          if cart_obj.get_cart_total() < coupon_obj[0].minimum_amount:
               messages.warning(request,f'Amount should be greater than {coupon_obj[0].minimum_amount}')
               return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
          
          if coupon_obj[0].is_expired:
 
               messages.warning(request,'Coupn expired')
               return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
          
          
          cart_obj.coupon=coupon_obj[0]
          cart_obj.save()

          messages.success(request,'Coupn applied')
          return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
     
     
    payment=None

    if cart_obj and cart_obj.get_cart_total():
     
       client=razorpay.Client(auth=(settings.RAZORPAY_KEY_ID,settings.RAZORPAY_KEY_SECRET))
       payment=client.order.create({'amount': cart_obj.get_cart_total() * 100,'currency':'INR','payment_capture':'1'})
       cart_obj.razor_pay_order_id =payment['id']
       cart_obj.save()

       print('************')
       print(payment)
       print('************')
    context={'cart':cart_obj,'payment':payment}
    
   

               

    return render(request, 'accounts/cart.html',context)

def remove_coupon(request, cart_id):
    cart = Cart.objects.get(uid=cart_id)
    cart.coupon = None
    cart.save()
    messages.success(request, 'Coupon removed')
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def success(request):
    razorpay_order_id=request.GET.get('razorpay_order_id')
    razorpay_payment_id=request.GET.get('razorpay_payment_id')
    razorpay_signature=request.GET.get('razorpay_signature')
    cart=Cart.objects.get(razor_pay_order_id=razorpay_order_id)

    cart.razor_pay_signature  = razorpay_signature
    cart.razor_pay_payment_id = razorpay_payment_id
    cart.is_paid= True
    cart.save()
    return redirect('cart')