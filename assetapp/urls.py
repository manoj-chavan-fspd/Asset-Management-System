from django.urls import path
from .views import * 

urlpatterns = [
    path('', asset_list, name='asset_list'),
    path('add/', add_asset, name='add_asset'),
    path('delete/<int:id>/',delete_asset, name='delete_asset'),
    path('excel/', export_assets_to_excel, name='export_excel')
]