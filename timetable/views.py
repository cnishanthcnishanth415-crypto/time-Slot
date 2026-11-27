from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import TimeSlot


# READ: Display all books
def slot_list(request):
    slots = TimeSlot.objects.all()
    return render(request, 'timetable.html', {'timetable': slots})
def add_slot(request):
    if request.method == 'POST':
        day = request.POST['day']
        start_time = request.POST['start_time']
        end_time = request.POST['end_time']
        subject_name = request.POST['subject_name']
        faculty_name = request.POST['faculty_name']
 

        TimeSlot.objects.create(
            day=day,
            start_time=start_time,
            end_time=end_time,
            subject_name=subject_name,
            faculty_name=faculty_name,
        )

        return redirect('slot_list')

    return render(request, 'curd/add_book.html')