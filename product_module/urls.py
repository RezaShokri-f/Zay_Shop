
from . import views

from django.urls import path


urlpatterns = [
    path('product/',views.product_list,name='product_list'),
    path('api/products/', views.ProductListAPIView.as_view(), name='api-products'),

    path('api/products/<int:pk>/', views.ProductDetailAPIView.as_view(), name='api-product-detail'),

    path('api/categories/', views.CategoryListAPIView.as_view(), name='api-categories'),

    path('api/brands/', views.BrandListAPIView.as_view(), name='api-brands'),
    path(
    'product/<int:pk>/',
    views.product_detail,
    name='product_detail'
    ),

]



