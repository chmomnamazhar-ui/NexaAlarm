from django.shortcuts import render
from alarms.models import Alarm
import json


def home(request):
    active_alarms = Alarm.objects.filter(is_active=True)

    context = {
        "active_alarms": active_alarms.count(),
        "alarm_times": json.dumps([
            {
                "time": alarm.time.strftime("%H:%M"),
                "label": alarm.label,
                "ringtone": alarm.ringtone,
            }
            for alarm in active_alarms
        ])
    }

    return render(request, "dashboard/dashboard.html", context)