
from django.shortcuts import render

from rest_framework import generics, filters

from .models import Product, Category, Brand

from .serializers import (
    ProductSerializer,
    CategorySerializer,
    BrandSerializer
)


# HTML Product Page
# def product_list1(request):
#     return render(request, 'product_module/product_list.html')


# API: Product List
class ProductListAPIView(generics.ListAPIView):

    serializer_class = ProductSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = ['title', 'short_description']

    ordering_fields = ['price', 'rating']

    def get_queryset(self):

        queryset = Product.objects.filter(is_active=True)

        category = self.request.query_params.get('category')
        brand = self.request.query_params.get('brand')

        if category:
            queryset = queryset.filter(category_id=category)

        if brand:
            queryset = queryset.filter(brand_id=brand)

        return queryset


# API: Product Detail
class ProductDetailAPIView(generics.RetrieveAPIView):

    queryset = Product.objects.filter(is_active=True)

    serializer_class = ProductSerializer


# API: Category List
class CategoryListAPIView(generics.ListAPIView):

    queryset = Category.objects.all()

    serializer_class = CategorySerializer


# API: Brand List
class BrandListAPIView(generics.ListAPIView):

    queryset = Brand.objects.all()

    serializer_class = BrandSerializer

import requests
from django.shortcuts import render


def product_list(request):

    api_url = 'http://127.0.0.1:8000/api/products/'

    category = request.GET.get('category')

    params = {}

    if category:
        params['category'] = category

    try:
        response = requests.get(
            api_url,
            params=params,
            timeout=10
        )
        response.raise_for_status()

        products = response.json()

        if isinstance(products, dict):
            products = products.get('results', [])

    except requests.RequestException:
        products = []

    return render(
        request,
        'product_module/product_list.html',
        {'products': products}
    )



from django.http import Http404


def product_detail(request, pk):

    api_url = f'http://127.0.0.1:8000/api/products/{pk}/'

    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()

        product = response.json()

    except requests.HTTPError:
        raise Http404("Product not found")

    except requests.RequestException:
        raise Http404("Could not connect to product API")

    return render(
        request,
        'product_module/product_detail.html',
        {'product': product}
    )

