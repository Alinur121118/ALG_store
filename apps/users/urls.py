from rest_framework.routers import DefaultRouter

from apps.users.views import UserAPI
from apps.products.views import ProductsAPI



router = DefaultRouter()
router.register('user', UserAPI, 'api_user')
router.register('products', ProductsAPI, 'api_products')



urlpatterns = router.urls