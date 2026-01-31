# views.py
from django.shortcuts import render
from .models import predict

def home(request):
    return render(request, 'index.html')

def input(request):
    return render(request, 'input.html')

def output(request):
    if request.method == "POST":
        try:
            # Read form inputs
            N = float(request.POST.get("N"))
            P = float(request.POST.get("P"))
            K = float(request.POST.get("K"))
            temperature = float(request.POST.get("temperature"))
            humidity = float(request.POST.get("humidity"))
            ph = float(request.POST.get("ph"))
            rainfall = float(request.POST.get("rainfall"))

            lst = [N, P, K, temperature, humidity, ph, rainfall]

            algo = request.POST.get("algo", "rf")

            # model prediction - returns crop name now
            result_crop = predict(lst, algo)

            return render(request, 'output.html', {"out": result_crop})

        except Exception as e:
            # show a helpful error back to the dev / user
            return render(request, 'output.html', {"out": f"Error: {e}"})

    return render(request, 'input.html')
