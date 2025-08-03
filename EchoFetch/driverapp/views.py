from django.shortcuts import render,redirect
from driverapp.models import DriverLogin
from echofechapp.models import WastePickup  # Assuming WastePickup is in echofechapp.models

# Create your views here.
def driver_login(request):
    if request.method == 'POST':
        demail = request.POST.get('driveremail')
        dpassword = request.POST.get('driverpassword')

        try:
            driver = DriverLogin.objects.get(driver_email=demail, driver_password=dpassword)
            request.session['driver_id'] = driver.driver_id
            return redirect('/driver_home')
        except DriverLogin.DoesNotExist:
            return redirect('/driver_login')

    return render(request, 'login_driver.html')


def driver_registration(request):
    if request.method == 'POST':
        dname = request.POST.get('name')
        demail = request.POST.get('email')
        dphone = request.POST.get('phone')
        dpassword = request.POST.get('password')  # Hash if needed
        license_number = request.POST.get('license_number')
        profile_picture = request.FILES.get('profile_picture')
        license_photo = request.FILES.get('license_photo')

        # Optional: check if email already exists

        driver = DriverLogin(
            driver_name=dname,
            driver_email=demail,
            driver_phone=dphone,
            driver_password=dpassword,
            license_number=license_number,
            profile_picture=profile_picture,
            license_photo=license_photo
        )
        driver.save()  # Save the object to the database

        return redirect('/driver_login')  # Redirect to login or another page

    return render(request, 'registration_driver.html')

def driver_home(request):
    driver_id = request.session.get('driver_id')
    driver = None
    profile_pic = None

    if driver_id:
        try:
            driver = DriverLogin.objects.get(driver_id=driver_id)
            profile_pic = driver.profile_picture.url if driver.profile_picture else None
        except DriverLogin.DoesNotExist:
            pass

    # Fetch only pending requests
    waste_requests = WastePickup.objects.filter(status='Pending').order_by('-pickup_date')

    return render(request, 'home_driver.html', {
        'waste_requests': waste_requests,
        'driver': driver,
        'driver_profile_pic': profile_pic
    })


from django.db.models import Q

def filter_requests(request, pickup_type):
    location_filter = request.GET.get('location')
    date_filter = request.GET.get('date')
    time_filter = request.GET.get('time')

    filters = {
        'pickup_type__iexact': pickup_type.lower(),
        'status': 'Pending'
    }
    if location_filter:
        filters['location__iexact'] = location_filter
    if date_filter:
        filters['pickup_date'] = date_filter
    if time_filter:
        filters['time_slot__iexact'] = time_filter

    waste_requests = WastePickup.objects.filter(**filters).order_by('-pickup_date')

    # Get distinct options for dropdowns
    location_choices = WastePickup.objects.filter(pickup_type__iexact=pickup_type.lower()).values_list('location', flat=True).distinct()
    time_choices = WastePickup.objects.filter(pickup_type__iexact=pickup_type.lower()).values_list('time_slot', flat=True).distinct()

    return render(request, 'residential_request.html', {
        'waste_requests': waste_requests,
        'pickup_type__iexact': pickup_type,
        'location_choices': location_choices,
        'time_choices': time_choices,
        'selected_location': location_filter,
        'selected_time': time_filter,
        'selected_date': date_filter
    })



def residential_requests(request):
    return filter_requests(request, 'Residential')

"""def bulk_requests(request):
    return filter_requests(request, 'Bulk')

def commercial_requests(request):
    return filter_requests(request, 'Commercial')
"""
