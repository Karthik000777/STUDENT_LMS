from django.shortcuts import render,redirect,get_object_or_404
from .models import StudentDetail
from .forms import StudentForm
from django.http import HttpResponse


def homepage(request):
    students_list = StudentDetail.objects.all()

    context = {
        "students": students_list
    }
    return render(request, "homepage.html", context)

def home(request):
    return render(request, "home.html")

def student(request):
    return render(request, "student.html")

# def add_student(request):
#     form = StudentForm()
#     context = {
#         "form": form
#     }
#     return render(request, "add_student.html", context)
def add_student(request):
    if request.method=="POST":
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('homepage')
        
    form=StudentForm()
    context = {
        "form": form
    }
    return render(request, "add_student.html", context)


def view_student(request):
    return render(request,"view_student.html") 

def view(request,id):
    # given_id=f'selected id is ={id}'
    # return HttpResponse(given_id)
#     if request.method=="POST":
#         form=StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('homepage')
    student=get_object_or_404(StudentDetail,pk=id)
    form=StudentForm(instance=student)
    context={
        "form":form
    }
    return render(request,"view_details.html",context)

# def delete_student(request, pk=id):
#     student = get_object_or_404(StudentDetail, pk=id)
#     student.delete()
#     return redirect('homepage')


def details(request, id):
    student = get_object_or_404(StudentDetail, pk=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()  # updates existing student
            return redirect("homepage")
    else:
        form = StudentForm(instance=student)

    context = {"form": form}
    return render(request, "view_details.html", context)


def delete_student(request, id):
    student = get_object_or_404(StudentDetail, pk=id)
    student.delete()
    return redirect("homepage")