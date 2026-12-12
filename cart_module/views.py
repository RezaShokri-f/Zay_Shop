

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F

from .models import CartItem
from product_module.models import Product


class CartView(LoginRequiredMixin, View):

    def get(self, request):

        cart_items = CartItem.objects.filter(
            user=request.user
        ).select_related('product')

        total_price = sum(
            item.subtotal for item in cart_items
        )

        context = {
            'cart_items': cart_items,
            'total_price': total_price,
        }

        return render(
            request,
            'cart_module/cart.html',
            context
        )




class AddToCartView(LoginRequiredMixin, View):

    def post(self, request, product_id):

        product = get_object_or_404(
            Product,
            id=product_id
        )

        try:
            quantity = int(request.POST.get('quantity', 1))
        except (ValueError, TypeError):
            quantity = 1

        quantity = max(1, min(quantity, 99))

        cart_item, created = CartItem.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )

        if not created:
            cart_item.quantity = quantity
            cart_item.save(update_fields=['quantity'])

        return redirect('cart')

class RemoveFromCartView(LoginRequiredMixin, View):

    def post(self, request, item_id):

        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            user=request.user
        )

        cart_item.delete()

        return redirect('cart')