from django.shortcuts import render, redirect, get_object_or_404
from .models import Alarm
from .forms import AlarmForm


def alarm_list(request):
    alarms = Alarm.objects.all()

    return render(request, "alarms/alarm_list.html", {
        "alarms": alarms
    })


def add_alarm(request):

    if request.method == "POST":
        form = AlarmForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("alarm_list")

    else:
        form = AlarmForm()

    return render(request, "alarms/alarm_form.html", {
        "form": form
    })


def edit_alarm(request, pk):

    alarm = get_object_or_404(Alarm, pk=pk)

    if request.method == "POST":

        form = AlarmForm(request.POST, instance=alarm)

        if form.is_valid():
            form.save()
            return redirect("alarm_list")

    else:

        form = AlarmForm(instance=alarm)

    return render(request, "alarms/alarm_form.html", {
        "form": form
    })


def delete_alarm(request, pk):

    alarm = get_object_or_404(Alarm, pk=pk)

    alarm.delete()

    return redirect("alarm_list")
def toggle_alarm(request, pk):

    alarm = get_object_or_404(Alarm, pk=pk)

    alarm.is_active = not alarm.is_active

    alarm.save()

    return redirect("alarm_list")