
from products.models import Product,SizeVariant
from django.shortcuts import render


from django.utils.text import slugify

# Create your views here.

       
def get_product(request,slug):
    try:
        product=Product.objects.get(slug=slug)
        context={'product': product}
        if request.GET.get('size'):
            size=request.GET.get('size')
            
             


            price=product.get_product_price_by_size(size)
            context['selected_size'] = size
            context['updated_price']=price
            print("Flavour variants:", product.flavour_variant.all())

        return render (request,'product/product.html',context=context)
    
    except Exception as e:
        print(e)
    
    return render (request,'product/product.html',context=context)


from django.shortcuts import render, get_object_or_404
from .models import Category

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()  # Using related_name="products" from Product model
    return render(request, 'product/category_detail.html', {
        "category": category,
        "products": products
    })
