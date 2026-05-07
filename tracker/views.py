import json
from django.shortcuts import render, redirect
from .models import Workout
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    if request.method == "POST":
        Workout.objects.create(
            user=request.user,
            exercise=request.POST.get('exercise'),
            sets=request.POST.get('sets'),
            reps=request.POST.get('reps'),
            weight=request.POST.get('weight')
        )
        return redirect('/')

    workouts = Workout.objects.filter(user=request.user)

    # Graph data
    labels = [w.exercise for w in workouts]
    weights = [w.weight for w in workouts]

    context = {
        'workouts': workouts,
        'labels': json.dumps(labels),
        'weights': json.dumps(weights)
    }

    return render(request, 'home.html', context)


def delete_workout(request, id):
    workout = Workout.objects.get(id=id)
    workout.delete()
    return redirect('/')


def edit_workout(request, id):
    workout = Workout.objects.get(id=id)

    if request.method == "POST":
        workout.exercise = request.POST.get('exercise')
        workout.sets = request.POST.get('sets')
        workout.reps = request.POST.get('reps')
        workout.weight = request.POST.get('weight')
        workout.save()
        return redirect('/')

    return render(request, 'edit.html', {'workout': workout})