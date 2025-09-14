from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import *

urlpatterns = [
    path('', customer_form, name='customer_form'),
    path('list/', customers_list, name='customers_list')
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)