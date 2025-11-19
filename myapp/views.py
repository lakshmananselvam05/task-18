from django.shortcuts import render,HttpResponse,redirect
from .models import *
from .froms import* 
from django.db.models import F, Q ,Count ,Max, Avg
from django.db.models import Sum,Max,Min,Count

# Create your views here.

def student_detilas(request):
    data=student.objects.all()
    dep=student.objects.filter(department='TIT')
    print(dep)
    mark=student.objects.filter(marks__gt=80)
    attens=student.objects.filter(attendance__lt=75)
    dep=student.objects.values_list('department',flat=True).distinct()
    c=student.objects.filter(Q(city="coimbatore") | Q(city="madurai"))
    print(c)
    add=student.objects.update(attendance=F("attendance")+5)
    print(add)
    att=student.objects.filter(attendance=0).delete()
    print(att)
    mak=student.objects.filter(fees_paid=F('marks')*100)
    print(mak)
    stu=student.objects.filter(year=3)
    all=student.objects.values('mentor','name')
    print(all)

    return render(request,'student.html',{'data':data,'dep':dep,'mark':mark,'attens':attens,'dp':dep,'city':c,'year':stu})
#---------------------------------------------------------------------------------------------------------------------------------->
def book_data(request):
    form = bookform()
    data = Book.objects.all()
    if request.method =="POST":
        form = bookform(request.POST)
        if form.is_valid():
            form.save()
        else:
            return HttpResponse("Error")
    return render(request,"book.html",{"data":data,"form":form}) 

def book_edit(request,book_id):
    data = Book.objects.get(id=book_id)
    form = bookform(instance=data)
    if request.method == "POST":
        form = bookform(instance=data,data=request.POST)
        if form.is_valid():
            form.save()
            return redirect("bok_create")
        else:
            return HttpResponse("Error")
        
    return render(request,"edit_book.html",{"form":form})

def book_delete(request,book_id):
    data = Book.objects.get(id=book_id)
    data.delete()
    return redirect("bok_create")

def dashboard(request):
        query = request.GET.get("q", "")
        search_result = Book.objects.filter(author__icontains=query)
        available_books = Book.objects.filter(is_available=True)
        ordered_books = Book.objects.order_by("-price")
        category_count = Book.objects.values("category").annotate(total=Count("id"))
        avg_price = Book.objects.aggregate(Avg("price"))["price__avg"]
        total_books = Book.objects.count()
        latest_books = Book.objects.order_by("-published_date")[:5]
        context = {
            "search_result": search_result,
            "available_books": available_books,
            "ordered_books": ordered_books,
            "category_count": category_count,
            "avg_price": avg_price,
            "total_books": total_books,
            "latest_books": latest_books,
            "query": query
        }
        return render(request, "dashboard.html", context)


    
