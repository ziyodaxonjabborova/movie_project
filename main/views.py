from django.shortcuts import render,redirect,get_object_or_404
from .models import Movie

def home(request): 
    data={
        "movies":Movie.objects.filter(is_active=True).order_by("-created_at")
    }
    
    return render(request,"index.html",context=data)

def detail(request,pk):
    movie=get_object_or_404(Movie,pk=pk)
    return render(request,"detail.html",context={"movie":movie})

def create(request):
    
    if request.method=="POST":
        Movie.objects.create(
            image=request.FILES.get("image"),
            title=request.POST.get("title"),
            year=request.POST.get("year"),
            genre=request.POST.get("genre"),
            duration=request.POST.get("duration"),
            desc=request.POST.get("desc"),
            director=request.POST.get("director")
        )
        return redirect("home")
    
    
    return render(request,"create.html")

def delete(request,pk):
    
    movie=get_object_or_404(Movie,pk=pk)
    
    if request.method=="POST":
        movie.delete()
        return redirect("home")
    
    return render(request,"delete.html",context={"movie":movie})

def update(request,pk):
    movie=get_object_or_404(Movie,pk=pk)
    
    if request.method=="POST":
        if request.FILES.get("image"):
            movie.image=request.FILES.get("image")
        movie.title=request.POST.get("title")
        movie.year=request.POST.get("year")
        movie.genre=request.POST.get("genre")
        movie.duration=request.POST.get("duration")
        movie.desc=request.POST.get("desc")
        movie.director=request.POST.get("director")
        
        movie.save()
      
        return redirect("home")
    
    return render(request,"update.html",context={"movie":movie})
    
