from django.shortcuts import render, redirect
from .models import Partners, Address, Partners_Products, Products

def main(request):
    partners = Partners.objects.all()
    address = Address.objects.all()
    context = {
        "partners": partners, "address": address
    }
    return render(request, "main.html", context)

def add_partner(request):
    if request.method == 'POST':
        index = request.POST.get('index')
        region = request.POST.get('region')
        city = request.POST.get('city')
        street = request.POST.get('street')
        home = request.POST.get('home')
        address = Address.objects.create(
            index=index,
            region=region,
            city=city,
            street=street,
            home=home,
        )
        type = request.POST.get('type')
        name = request.POST.get('name')
        director = request.POST.get('director')
        mail = request.POST.get('mail')
        phone_number = request.POST.get('phone_number')
        inn = request.POST.get('inn')
        rating = request.POST.get('rating')
        Partners.objects.create(
            type=type,
            name=name,
            director=director,
            mail=mail,
            phone_number=phone_number,
            inn=inn,
            address=address,
            rating=rating
        )
        return redirect(main)
    return redirect(main)


def edit_partner(request, partner_id):
    if request.method == 'POST':
        partner = Partners.objects.get(id=partner_id)
        partner.type = request.POST.get('type')
        partner.name = request.POST.get('name')
        partner.director = request.POST.get('director')
        partner.mail = request.POST.get('mail')
        partner.phone_number = request.POST.get('phone_number')
        partner.inn = request.POST.get('inn')
        partner.address.index = request.POST.get('index')
        partner.address.region = request.POST.get('region')
        partner.address.city = request.POST.get('city')
        partner.address.street = request.POST.get('street')
        partner.address.home = request.POST.get('home')
        partner.rating = request.POST.get('rating')
        partner.address.save()
        partner.save()
    return redirect('main')

def history(request, partner_id):
    try:
        partner = Partners.objects.get(id=partner_id)
        sales = Partners_Products.objects.filter(partner_id=partner_id)
        product = Products.objects.get(id=partner_id)
    except Exception as e:
        return HttpResponse(f"Произошла другая ошибка: {e}")
    return render(request,'history.html', { 'sales': sales, 'partner': partner, 'product': product})


def method(request):
    result = ""
    form_data = {}
    if request.method == 'POST':
        product_type_id = int(request.POST.get('product_type_id', 0))
        material_type_id = int(request.POST.get('material_type_id', 0))
        quantity_produced = int(request.POST.get('quantity_produced', 0))
        parameter1 = float(request.POST.get('parameter1', 0))
        parameter2 = float(request.POST.get('parameter2', 0))
        form_data = {
            'product_type_id': product_type_id,
            'material_type_id': material_type_id,
            'quantity_produced': quantity_produced,
            'parameter1': parameter1,
            'parameter2': parameter2,
        }
        calculated_amount = Partners_Products.calculate_material_needed(
            product_type_id,
            material_type_id,
            quantity_produced,
            parameter1,
            parameter2
        )
        result = f"Необходимое количество материала: {calculated_amount} единиц"
    return render(request, 'method.html', {'result': result, 'form_data': form_data})