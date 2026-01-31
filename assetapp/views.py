from django.shortcuts import render, redirect
from .models import Asset
import openpyxl
from django.http import HttpResponse


def asset_list(request):
    assets = Asset.objects.all() 
    return render(request, 'assetapp/index.html', {'assets': assets})


def add_asset(request):
    if request.method == "POST":
        name = request.POST.get('name')
        m_make = request.POST.get('m_make')
        m_model= request.POST.get('m_model')
        reg_no = request.POST.get('reg_no')
        category = request.POST.get('category')
        pdate = request.POST.get('pdate')
        mdate = request.POST.get('mdate')
        
        created = Asset.objects.update_or_create(
            registration_no=reg_no,
            defaults={
                'name': name,
                'make': m_make,
                'model': m_model,
                'category': category,
                'purchase_date': pdate,
                'maintenance_date': mdate,
            },
        )

        if created:
            print("New Asset has been added.")
        else:
            print(f"The maintenance date for Registration No. {reg_no} has been updated.")
        
        return redirect('asset_list')
    return render(request, 'assetapp/add.html')


def delete_asset(request, id):
    asset = Asset.objects.get(id=id)
    asset.delete()
    return redirect('asset_list')


def export_assets_to_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Workshop Assets"
    headers = ['Name', 'Make', 'Model', 'Reg No', 'Category', 'Purchase Date', 'Maintenance Date', 'Status']
    ws.append(headers)
    assets = Asset.objects.all()
    for obj in assets:
        ws.append([
            obj.name, 
            obj.make, 
            obj.model, 
            obj.registration_no, 
            obj.category, 
            str(obj.purchase_date), 
            str(obj.maintenance_date),
            obj.status
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="workshop_assets.xlsx"'
    
    wb.save(response)
    return response


        