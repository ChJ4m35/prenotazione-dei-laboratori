from django.contrib import admin

from .models import Reservation, Room


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("room", "date", "start_time", "end_time")
    list_select_related = ("room",)
    ordering = ("date", "start_time")
    readonly_fields = ("created_by", "updated_at")

    @admin.display(description="ora di fine")
    def end_time(self, obj):
        return obj.end_time

    def save_model(self, request, obj, form, change):
        obj.save(request.user)

    def delete_model(self, request, obj):
        obj.delete(request.user)

    def delete_queryset(self, request, queryset):
        for obj in queryset:
            obj.delete(request.user)
