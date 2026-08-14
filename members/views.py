from django.shortcuts import get_object_or_404, render

from .models import Member


def members(request):
    all_members = Member.objects.all()
    return render(request, "members/first.html", {"all_members": all_members})

def home(request):
    return render(request, "members/home.html")


def details(request, id):
    member = get_object_or_404(Member, id=id)
    return render(request, "members/details.html", {"member": member})