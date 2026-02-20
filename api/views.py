from django.shortcuts import render

def login_view(request):
    return render(request, 'login.html')

def donar(request):
    return render(request, 'donar.html')

def recipitant(request):   # ← THIS WAS MISSING
    return render(request, 'recipitant.html')

def bloodcamp(request):
    return render(request, 'bloodcamp.html')

def medicine(request):
    return render(request, 'medicine.html')

def emergency(request):
    return render(request, 'emergency.html')

def physiotheraphy(request):
    return render(request, 'physiotheraphy.html')

def bloodbank(request):
    return render(request, 'bloodbank.html')

def homenurse(request):
    return render(request, 'homenurse.html')
