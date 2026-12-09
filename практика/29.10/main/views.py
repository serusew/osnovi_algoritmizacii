from decimal import Decimal, ROUND_HALF_UP
from django.shortcuts import render
from .forms import DeliveryForm


def delivery(request):
    form = DeliveryForm(request.POST if request.method == "POST" else None)
    total = None
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        rates = {"standard": 1, "express": Decimal("1.5"), "same_day": 2}
        total = (300 + 30 * data["weight"]) * rates[data["service"]]
        if data["promo_code"]:
            total *= Decimal("0.90")
        total = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return render(request, "demo/delivery.html", {"form": form, "total": total})
