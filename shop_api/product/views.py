from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Review, Category
from .serializers import ProductDetailSerializers, ProductListSerializers
from .serializers import ReviewDetailSerializers, ReviewListSerializers
from .serializers import CategoryDetailSerializers, CategoryListSerializers


@api_view(['GET'])
def product_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(
            data={'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    data = ProductDetailSerializers(product).data
    return Response(
        data=data
    )


@api_view(['GET'])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(
            data={'error': 'Review not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    data = ReviewDetailSerializers(review).data
    return Response(
        data=data
    )


@api_view(['GET'])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(
            data={'error': 'Category not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    data = CategoryDetailSerializers(category).data
    return Response(
        data=data
    )


@api_view(['GET'])
def product_list_api_view(request):
    products = Product.objects.all()
    data = ProductListSerializers(instance=products, many=True).data
    return Response(
        data=data,
        status=status.HTTP_200_OK
    )


@api_view(['GET'])
def review_list_api_view(request):
    reviews = Review.objects.all()
    data = ReviewListSerializers(instance=reviews, many=True).data
    return Response(
        data=data,
        status=status.HTTP_200_OK
    )


@api_view(['GET'])
def category_list_api_view(request):
    categories = Category.objects.all()
    data = CategoryListSerializers(instance=categories, many=True).data
    return Response(
        data=data,
        status=status.HTTP_200_OK
    )