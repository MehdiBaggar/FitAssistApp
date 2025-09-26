from django.shortcuts import render
from .models import Exercise


def exercise_list(request):
    target_muscle = request.GET.get('muscle', None)
    if target_muscle:
        exercises = Exercise.objects.filter(target_muscle__iexact=target_muscle)
    else:
        exercises = Exercise.objects.all()

    return render(request, 'exercises.html', {'exercises': exercises})
