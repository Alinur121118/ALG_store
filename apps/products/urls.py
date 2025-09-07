from django.urls import path

from apps.products.views import ProductAPIView, ProductCreateAPIView, ProductDetailAPIView, ProductUpdateAPIView, ProductDeleteAPIView

urlpatterns = [
    path('product/', ProductAPIView.as_view(), name='user_api'),
    path('create_product/', ProductCreateAPIView.as_view(), name='user_create_api'),
    path('detail_product/<int:pk>', ProductDetailAPIView.as_view(), name='user_detail_api'),
    path('update_product/<int:pk>', ProductUpdateAPIView.as_view(), name='user_update_api'),
    path('delete_product/<int:pk>', ProductDeleteAPIView.as_view(), name='user_delete_api'),
]