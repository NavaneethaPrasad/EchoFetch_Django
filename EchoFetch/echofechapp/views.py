from django.shortcuts import render,redirect
from .models import  UsersLogin,WastePickup
from django.utils.dateparse import parse_date
import json

# Create your views here.
def home(request):
    return render(request,'home_common.html')
def user_login(request):
    if request.method=='POST':
        uemail = request.POST.get('useremail')
        upassword = request.POST.get('userpassword')
        try:
            user=UsersLogin.objects.get(user_email=uemail,user_password=upassword)
            if user:
                request.session['User_id']=user.user_id
                return redirect('/customer_home')
        except UsersLogin.DoesNotExist:
            return redirect('/customer_login')
    return render(request,'login_customer.html')
def user_registration(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        uaddress=request.POST.get('useraddress')
        uemail=request.POST.get('useremail')
        uphone=request.POST.get('userphone')
        upassword=request.POST.get('userpassword')
        uimage=request.FILES.get('userimage')
        register= UsersLogin(
            user_name=uname,
            user_address=uaddress,
            user_email=uemail,
            user_phone=uphone,
            user_password=upassword,
            user_image=uimage,
        )
        register.save()
        return redirect('/customer_login')
    return render(request,"Registration_customer.html")
def customer_home(request):
    user_id=request.session.get('User_id')
    user=None
    profile_pic=None
    if user_id:
        try:
            user=UsersLogin.objects.get(user_id=user_id)
            profile_pic=user.user_image.url if user.user_image else None
        except UsersLogin.DoesNotExit:
            pass
    return render(request,'home_customer.html',{'profile_pic':profile_pic,'user':user})
def edit_profile(request):
    user_id = request.session.get('User_id')
    if not user_id:
        return redirect('/customer_login')

    try:
        user = UsersLogin.objects.get(user_id=user_id)
    except UsersLogin.DoesNotExist:
        return redirect('/customer_login')

    if request.method == 'POST':
        user.user_name = request.POST.get('username')
        user.user_address = request.POST.get('useraddress')
        user.user_email = request.POST.get('useremail')
        user.user_phone = request.POST.get('userphone')
        if request.FILES.get('userimage'):
            user.user_image = request.FILES.get('userimage')
        user.save()
        return redirect('/customer_home')

    return render(request, 'edit_profile_customer.html', {'user': user})

def residential_trash_pickup(request):
    if 'User_id' not in request.session:
        return redirect('/customer_login')

    try:
        user = UsersLogin.objects.get(user_id=request.session['User_id'])
    except UsersLogin.DoesNotExist:
        return redirect('/customer_login')

    if request.method == 'POST':
        phone = request.POST.get('userphone')
        address = request.POST.get('address')
        description = request.POST.get('description')
        quantity = request.POST.get('quantity')
        location = request.POST.get('location')
        pickup_date = request.POST.get('pickup_date')
        time_slot = request.POST.get('time_slot')
        image = request.FILES.get('waste_image')
        waste_types = json.dumps(request.POST.getlist('waste_type'))

        pickup = WastePickup(
            user=user,
            name=user.user_name,
            email=user.user_email,
            phone=phone,
            address=address,
            pickup_type='residential',
            waste_types=waste_types,
            description=description,
            quantity=quantity,
            location=location,
            pickup_date=parse_date(pickup_date),
            time_slot=time_slot.lower(),
            image=image
        )
        pickup.save()
        return render(request, 'pickup_success.html')

    return render(request, 'residential_trash_pickup.html', {'user': user})

def bulk_trash_pickup(request):
    if 'User_id' not in request.session:
        return redirect('/customer_login')

    try:
        user = UsersLogin.objects.get(user_id=request.session['User_id'])
    except UsersLogin.DoesNotExist:
        return redirect('/customer_login')

    if request.method == 'POST':
        phone = request.POST.get('userphone')
        address = request.POST.get('address')
        description = request.POST.get('description')
        location = request.POST.get('location')
        pickup_date = request.POST.get('pickup_date')
        time_slot = request.POST.get('time_slot')
        image = request.FILES.get('waste_image')

        pickup = WastePickup(
            user=user,
            name=user.user_name,
            email=user.user_email,
            phone=phone,
            address=address,
            pickup_type='bulk',
            waste_types=None,  # or empty string
            description=description,
            quantity=None,
            location=location,
            pickup_date=parse_date(pickup_date),
            time_slot=time_slot.lower(),
            image=image
        )
        pickup.save()
        return render(request, 'pickup_success.html')

    return render(request, 'bulk_trash_pickup.html', {'user': user})

def commercial_trash_pickup(request):
    if 'User_id' not in request.session:
        return redirect('/customer_login')

    try:
        user = UsersLogin.objects.get(user_id=request.session['User_id'])
    except UsersLogin.DoesNotExist:
        return redirect('/customer_login')

    if request.method == 'POST':
        phone = request.POST.get('userphone')
        address=request.POST.get('address')
        description = request.POST.get('description')
        quantity = request.POST.get('quantity')
        location = request.POST.get('location')
        pickup_date = request.POST.get('pickup_date')
        time_slot = request.POST.get('time_slot')
        image = request.FILES.get('waste_image')
        waste_types = json.dumps(request.POST.getlist('waste_type'))

        pickup = WastePickup(
            user=user,
            name=user.user_name,
            email=user.user_email,
            phone=phone,
            address=address,
            pickup_type='commercial',
            waste_types=waste_types,
            description=description,
            quantity=quantity,
            location=location,
            pickup_date=parse_date(pickup_date),
            time_slot=time_slot.lower(),
            image=image
        )
        pickup.save()
        return render(request, 'pickup_success.html')

    return render(request, 'commercial_trash_pickup.html', {'user': user})

def pickup_success(request):
    return render(request, 'pickup_success.html')

def logout_user(request):
    request.session.flush()  # Clears all session data
    return redirect('/customer_login')
