from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from .models import crud_css
from django.urls import reverse

def home(request):
    members = crud_css.objects.all()   # fetch all records
    template = loader.get_template('home.html')
    context = {
        'members': members
    }
    return HttpResponse(template.render(context, request))

def delete(request, id):
    member = crud_css.objects.get(id=id)
    member.delete()
    return HttpResponseRedirect(reverse('home'))


def add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mno = request.POST.get("mno")
        password = request.POST.get("password")

        crud_css.objects.create(
            name=name,
            email=email,
            mno=mno,
            password=password
        )
        return HttpResponseRedirect(reverse('home'))  # redirect after insert

    template = loader.get_template('add.html')
    return HttpResponse(template.render({}, request))
def update(request, id):
    member = crud_css.objects.get(id=id)
    if request.method == "POST":
        member.name = request.POST.get("name")
        member.email = request.POST.get("email")
        member.mno = request.POST.get("mno")
        member.password = request.POST.get("password")
        member.save()
        return HttpResponseRedirect(reverse('home'))

    template = loader.get_template('update.html')
    context = {'member': member}
    return HttpResponse(template.render(context, request))

