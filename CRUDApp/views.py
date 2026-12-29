from django.shortcuts import render, redirect
from . forms import CRUDForms, CRUDEmail
from . models import CRUDModel
from django.core.mail import send_mail
# Create your views here.
def homePage(request):
    theData = CRUDModel.objects.all()
    return render(request, 'homepage.html', {'data': theData})

def work(request):
    TheForm = CRUDForms()
    if request.method == 'POST':
        TheForm = CRUDForms(request.POST)
        if TheForm.is_valid():
            TheForm.save()
            return redirect('homePage')
    return render(request, 'work.html',
                  {'Theform': TheForm}
                  )

def Detailspage(request, id_page):
    TheDataDetails = CRUDModel.objects.get(pk=id_page)
    return render(request, 'editpage.html',
                  {'TheDataDetails': TheDataDetails}
                  )    
    
def email(request):
    TheEmailform = CRUDEmail()
    
    if request.method == "POST":

        TheEmailform = CRUDEmail(request.POST)

        if TheEmailform.is_valid():

            recipient = TheEmailform.cleaned_data["recipient"]
            subject = TheEmailform.cleaned_data["subject"]
            message = TheEmailform.cleaned_data["message"]

            send_mail(
                subject,
                message,
                None,
                [recipient],
            )

            return redirect("homePage")
    return render(request, 'forms.html', {'TheEmailform': TheEmailform})   