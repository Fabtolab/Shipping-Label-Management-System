from django.contrib import admin
from django.urls import path

from labels.views import (
    home,
    ShippingLabelListView,
    ShippingLabelDetailView
)


urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/labels/', ShippingLabelListView.as_view()),
    path('api/labels/<int:pk>/', ShippingLabelDetailView.as_view()),
]