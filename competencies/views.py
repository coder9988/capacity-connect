from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import EmployeeCompetency


@login_required
def competency_list(request):
    if request.user.role == "employee":
        records = EmployeeCompetency.objects.filter(employee=request.user).select_related("competency")
    else:
        records = EmployeeCompetency.objects.select_related("employee", "competency")
    return render(request, "competencies/list.html", {"records": records})
