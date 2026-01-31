from django.urls import path
from .views import *  # Apne app ke views ko import karein

urlpatterns = [
    # path(url_pattern, function_name, nickname)
    path('', asset_list, name='asset_list'),
    path('add/', add_asset, name='add_asset'),
    path('delete/<int:id>/',delete_asset, name='delete_asset'),
    path('excel/', export_assets_to_excel, name='export_excel')
]