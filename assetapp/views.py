from django.shortcuts import render, redirect
from .models import Asset
import openpyxl
from django.http import HttpResponse

# 1. View all assets (Read)
def asset_list(request):
    # Database se saara data nikalna
    assets = Asset.objects.all() 
    # 'assetapp/index.html' isliye kyunki aapka folder 'assetapp' hai
    return render(request, 'assetapp/index.html', {'assets': assets})

# 2. Add new asset (Create)
def add_asset(request):
    if request.method == "POST":
        # Extract data from a form and store it in a MySQL database.
        name = request.POST.get('name')
       
        m_make = request.POST.get('m_make')
        m_model= request.POST.get('m_model')
        reg_no = request.POST.get('reg_no')
        category = request.POST.get('category')
        pdate = request.POST.get('pdate')
        mdate = request.POST.get('mdate')
        
        Asset.objects.create(
            name=name, 
           make = m_make,
            model=m_model,
           registration_no= reg_no,
            category=category,
            purchase_date=pdate,
            maintenance_date=mdate

        )
        return redirect('asset_list')
    return render(request, 'assetapp/add.html')

def delete_asset(request, id):
    # Find and delete the asset based on ID."
    asset = Asset.objects.get(id=id)
    asset.delete()
    return redirect('asset_list')

def export_assets_to_excel(request):
    # 1. Excel Workbook aur Sheet banana
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Workshop Assets"

    # 2. Excel ke headers (Column names)
    headers = ['Name', 'Make', 'Model', 'Reg No', 'Category', 'Purchase Date', 'Maintenance Date', 'Status']
    ws.append(headers)

    # 3. Database se data nikal kar rows add karna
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

    # 4. Browser ko file bhejna
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="workshop_assets.xlsx"'
    
    wb.save(response)
    return response