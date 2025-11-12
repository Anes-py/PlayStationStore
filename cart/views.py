from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from cart.forms import AddToCartForm
from cart.models import Cart, CartItem
from products.models import Product


def add_to_cart(request, product_slug):
    form = AddToCartForm(request.POST)
    product = get_object_or_404(Product, slug=product_slug)

    if form.is_valid():
        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
        else:
            if not request.session.session_key:
                request.session.create()
            cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)

        # برای محصول type != "A"، capacity را None قرار دهید
        capacity = form.cleaned_data.get('capacity') or None

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            capacity_id=capacity
        )

        if created:
            cart_item.quantity = form.cleaned_data['quantity']
        else:
            # جمع کردن تعداد اگر قبلا وجود داشت
            cart_item.quantity += form.cleaned_data['quantity']

        cart_item.save()

        messages.success(request, 'محصول با موفقیت به سبد خرید اضافه شد.')

    return redirect("home")



def cart_detail(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)

    return render(request, 'cart/cart-detail.html', {'cart': cart})
