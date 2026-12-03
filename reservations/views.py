from datetime import date

from django.shortcuts import render
from django.utils import timezone

from .models import Reservation


def reservation_list(request):
    requested_date = request.GET.get("giorno", "").strip()
    invalid_date = False

    if requested_date:
        try:
            selected_date = date.fromisoformat(requested_date)
        except ValueError:
            invalid_date = True
            selected_date = timezone.localdate()
    else:
        selected_date = timezone.localdate()

    reservations = (
        Reservation.objects.filter(date=selected_date)
        .select_related("room")
        .order_by("start_time", "room__name")
    )

    context = {
        "selected_date": selected_date,
        "reservations": reservations,
        "invalid_date": invalid_date,
    }
    return render(request, "reservations/reservation_list.html", context)
