
from django.shortcuts import render
from .models import Product
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import Order, OrderItem

def home(request):
    products = Product.objects.all()

    return render(request, 'home.html', {
        'products': products
    })

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)

        cart = request.session.get('cart', {})

        product_id = str(product.id)

        cart[product_id] = cart.get(product_id, 0) + 1

        request.session['cart'] = cart

        request.session.modified = True

    return redirect('view_cart')


def view_cart(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    total = 0

    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('view_cart')
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'product_detail.html', {
        'product': product
    })
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})
@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    if request.method == 'POST':
        address = request.POST.get('address', '').strip()

        if not address:
            return render(request, 'checkout.html', {
                'error': 'Please enter your delivery address.'
            })

        products = Product.objects.filter(id__in=cart.keys())

        if products.count() != len(cart):
            return redirect('view_cart')

        total = sum(
            product.price * cart[str(product.id)]
            for product in products
        )

        with transaction.atomic():
            order = Order.objects.create(
                user=request.user,
                total_amount=total,
                address=address
            )

            for product in products:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=cart[str(product.id)],
                    price=product.price
                )

        request.session['cart'] = {}
        return render(request, 'order_success.html', {
            'order': order
        })

    return render(request, 'checkout.html')