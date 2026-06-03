from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth import logout

def index(request):
    return HttpResponse('Hn g Usatad')  
def about():
    return("hello"),


def pageNumber(request,pageid):
    return HttpResponse(pageid)


def home_view(request):
    """Logs out user when visiting root page"""
    logout(request)
    values={
        'FirstServiceHeading':'Residential Projects',
        'FirstServiceContent':'Content can be pass here In dictionary',
        'SecondServiceHeading':'Residential Projects',
        'SecondServiceContent':'Content can be pass here In dictionary',
        'ThirdServiceHeading':'Residential Projects',
        'ThirdServiceContent':'Content can be pass here In dictionary',
        
        'FirstGridHeading':'Residential Projects',
        'FirstGridContent':'Content can be Pass here In dictionary',
        'SecondGridHeading':'Commercial Projects',
        'SecondGridContent':'Content can be Pass here In dictionary',
        'ThirdGridHeading':'Consultation',
        'ThirdGridContent':'Content can be Pass here In dictionary',
    }
    return render(request, 'home.html',values)

def dynamic_view(request):
    """Home page view without logout - used for navbar navigation"""
    values={
        'FirstServiceHeading':'Residential Projects',
        'FirstServiceContent':'Content can be pass here In dictionary',
        'SecondServiceHeading':'Residential Projects',
        'SecondServiceContent':'Content can be pass here In dictionary',
        'ThirdServiceHeading':'Residential Projects',
        'ThirdServiceContent':'Content can be pass here In dictionary',
        
        'FirstGridHeading':'Residential Projects',
        'FirstGridContent':'Content can be Pass here In dictionary',
        'SecondGridHeading':'Commercial Projects',
        'SecondGridContent':'Content can be Pass here In dictionary',
        'ThirdGridHeading':'Consultation',
        'ThirdGridContent':'Content can be Pass here In dictionary',
    }
    return render(request, 'home.html',values)

def services_view(request):
    """Services page view - same content as home but without 'Our Services' section"""
    values={
        'FirstGridHeading':'Residential Projects',
        'FirstGridContent':'Content can be Pass here In dictionary',
        'SecondGridHeading':'Commercial Projects',
        'SecondGridContent':'Content can be Pass here In dictionary',
        'ThirdGridHeading':'Consultation',
        'ThirdGridContent':'Content can be Pass here In dictionary',
    }
    return render(request, 'services.html', values)

def InverterShop(request):
    return render(request,'Inverter_shop.html')

def solarShop(request):
    return render(request,'solarPanels_shop.html')
def adminPanel(request):
    return render(request,'admin.html')