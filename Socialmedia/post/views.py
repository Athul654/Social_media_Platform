from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.template import loader
from django.http import HttpResponseRedirect
from django.urls import reverse


from .models import Post

# Create your views here.

def home(request):
    template= loader.get_template('home.html')
    return HttpResponse(template.render())

def add(request):
    template= loader.get_template('add.html')
    return HttpResponse(template.render({},request))

def adddetails(request):
    if request.method == "POST":
        name = request.POST.get('name')
        scientificname = request.POST.get('scientificname')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # SAFE

        post = Post(
            name=name,
            scientificname=scientificname,
            price=price,
            description=description,
            image=image
        )
        post.save()
        return redirect('viewpost')

def viewpost(request):
    posts = Post.objects.all()
    template= loader.get_template('viewpost.html')
    context = {
        'posts': posts,
    }
    return HttpResponse(template.render(context, request))

def updaterecord(request, id):
    x = request.POST.get('name')
    y = request.POST.get('scientificname')
    z = request.POST.get('price')
    a = request.POST.get('description')
    p=Post.objects.get(id=id)
    p.name=x
    p.scientificname=y
    p.price=z
    p.description=a
    p.save()
    return HttpResponseRedirect(reverse('viewpost'))

def update(request, id):
    post = Post.objects.get(id=id)
    template = loader.get_template('update.html') 
    context = {
        'post': post,
    }
    return HttpResponse(template.render(context, request))


def delete(request, id):
    member=Post.objects.get(id=id)
    member.delete()
    return HttpResponseRedirect(reverse('viewpost'))