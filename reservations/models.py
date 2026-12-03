from datetime import datetime, timedelta

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone


class Room(models.Model):
    name = models.CharField("nome", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "aula"
        verbose_name_plural = "aule"

    def __str__(self):
        return self.name


class Reservation(models.Model):
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="reservations",
        verbose_name="aula",
    )
    date = models.DateField("giorno")
    start_time = models.TimeField("ora di inizio")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_reservations",
        editable=False,
        verbose_name="creata da",
    )
    updated_at = models.DateTimeField("ultimo salvataggio", editable=False)

    class Meta:
        ordering = ["date", "start_time", "room"]
        verbose_name = "prenotazione"
        verbose_name_plural = "prenotazioni"
        constraints = [
            models.UniqueConstraint(
                fields=["room", "date", "start_time"],
                name="unique_room_date_start_time",
            ),
            models.CheckConstraint(
                condition=Q(start_time__minute=0) & Q(start_time__second=0),
                name="reservation_start_time_on_hour",
            ),
        ]

    def __str__(self):
        return f"{self.room} - {self.date} {self.start_time:%H:%M}"

    @property
    def end_time(self):
        if self.start_time is None:
            return None
        start = datetime.combine(datetime.min.date(), self.start_time)
        return (start + timedelta(hours=1)).time()

    def clean(self):
        super().clean()
        errors = {}

        if self.start_time is not None and (
            self.start_time.minute
            or self.start_time.second
            or self.start_time.microsecond
        ):
            errors["start_time"] = (
                "L'ora di inizio deve essere all'inizio di un'ora."
            )

        if (
            self.room_id is not None
            and self.date is not None
            and self.start_time is not None
        ):
            overlapping = Reservation.objects.filter(
                room_id=self.room_id,
                date=self.date,
                start_time=self.start_time,
            )
            if self.pk is not None:
                overlapping = overlapping.exclude(pk=self.pk)
            if overlapping.exists():
                errors["start_time"] = (
                    "Esiste già una prenotazione per quest'aula in questo "
                    "giorno e ora."
                )

        if errors:
            raise ValidationError(errors)

    @staticmethod
    def _check_user(user):
        if (
            user is None
            or not getattr(user, "is_authenticated", False)
            or getattr(user, "pk", None) is None
        ):
            raise PermissionDenied("È richiesto un utente autenticato.")

    def save(self, user, *args, **kwargs):
        self._check_user(user)

        if self.pk is None:
            self.created_by = user
        else:
            original = type(self).objects.get(pk=self.pk)
            if original.created_by_id != user.pk:
                raise PermissionDenied(
                    "Solo l'utente che ha creato la prenotazione può "
                    "modificarla."
                )
            self.created_by = original.created_by

        self.updated_at = timezone.now()
        self.full_clean()
        return super().save(*args, **kwargs)

    def delete(self, user, *args, **kwargs):
        self._check_user(user)

        if self.pk is None:
            raise ValueError("La prenotazione non è stata ancora salvata.")

        original = type(self).objects.get(pk=self.pk)
        if original.created_by_id != user.pk:
            raise PermissionDenied(
                "Solo l'utente che ha creato la prenotazione può eliminarla."
            )

        return super().delete(*args, **kwargs)
