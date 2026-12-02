from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm, ComplaintForm
from .models import Complaint

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})

@login_required
def dashboard(request):
    complaints = Complaint.objects.filter(user=request.user)
    context = {
        "complaints": complaints[:5],
        "total_count": complaints.count(),
        "submitted_count": complaints.filter(status="Submitted").count(),
        "progress_count": complaints.filter(status="In Progress").count(),
        "resolved_count": complaints.filter(status="Resolved").count(),
    }
    return render(request, "complaints/dashboard.html", context)

@login_required
def complaint_list(request):
    complaints = Complaint.objects.filter(user=request.user)
    status = request.GET.get("status", "")
    if status:
        complaints = complaints.filter(status=status)
    return render(request, "complaints/complaint_list.html", {
        "complaints": complaints,
        "selected_status": status,
        "status_choices": Complaint.STATUS_CHOICES,
    })

@login_required
def complaint_create(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            messages.success(request, "Your complaint has been submitted successfully.")
            return redirect("complaint_detail", pk=complaint.pk)
    else:
        form = ComplaintForm()
    return render(request, "complaints/complaint_form.html", {"form": form})

@login_required
def complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk, user=request.user)
    return render(request, "complaints/complaint_detail.html", {"complaint": complaint})
