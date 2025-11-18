from django.shortcuts import render,HttpResponse,redirect

from mypro.myapp import froms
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

def book_detilas(request):
    form=bookform()
    data=Book.objects.all()
    if request.method=="POST":
        form=bookform(request.POST)
        if form.is_valid():
            form.save()
        else:
            return HttpResponse('error')
    return render(request,'book.html',{'form':form,'data':data})

def book_edit(request,bo_id):
    pro=Book.objects.get(id=bo_id)
    form=bookform(instance=pro)  
    if request.method == "POST":
        form =bookform(instance=pro, data=request.POST)  
        if form.is_valid():
            form.save()
            return redirect("book")
    return render(request,"book_edit.html",{"form":form})

def prodcut_delete(request,bo_id):
    pro=Book.objects.get(id=bo_id)
    print(pro)
    pro.delete()
    return redirect('book')
def book_dashbord(request):
    serach=request.GET.get('search')
    books= Book.objects.all()

    if serach:
        books=books.filter(author_icontains=serach)   

    context ={
        'avilable_book':Book.objects.filter(is_available=True),
        'ordered_book':Book.objects.order_by('-price'),
        'category_count':Book.objects.values('category').annotate(total=Count('id')),
        'avg_price':Book.objects.aaggregate(Avg('price')),
        'total_book':Book.objects.count(),
        'letest_book':Book.objects.order_by('-published_data')[:5],
        'books':books
    }   
    return render(request,'dashbored.html',context)  


    
