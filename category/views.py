from django.shortcuts import render, redirect

categories = [
    {
        "id" : 1,
        "name" : "cate 001"
    },
    {
        "id" : 2,
        "name" : "cate 002"
    },
    {
        "id" : 3,
        "name" : "cate 003"
    },
]

# Create your views here.
def index(request):

    return render(request, "category/index.html", {"categories": categories})

def create(request):
    if request.method == "POST":
        name = request.POST.get('name')

        if name:
            print(f"Category Name {name}")
            return redirect('category:index');

    return render(request, "category/create.html")

def edit(request, id):

    data = []

    for item in categories:
        if item.get("id") == id:
            data = item
            break
    
    return render(request, "category/edit.html", {"category":data})