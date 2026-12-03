from django.shortcuts import render, redirect
from .models import Item, National_Id, Student_Id, Birth_Certificate, Key, phone, lap, debitcard, ex_book, diary, report
from .forms import NationForm, StudentForm, BcertForm, KeyForm, phoneForm, laptopForm, DebiForm, exbookForm, diaryform
from django.contrib.auth.decorators import login_required

from .models import NewsletterUser
from django.utils import timezone

from django.http import JsonResponse


def index(request):
    """Home page for lost and found"""
    #items = Item.ItemType.choices
    #d= dict(Item)
    #context = d

    return render(request, 'lostandfound/index.html')

def about(request):
    """About page"""
    return render(request, 'lostandfound/about.html')

def new_Id(request):
    """Add a new national id"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = NationForm()

    else:
        # POST data submitted; process data
        form = NationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/new_Id.html', context)

def stud_Id(request):
    """Add a new student Id"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = StudentForm()

    else:
        # POST data submitted; process data
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/stud_Id.html', context)

def b_Id(request):
    """Add details for a birth certificate"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = BcertForm()

    else:
        # POST data submitted; process data
        form = BcertForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/b_Id.html', context)

def k_Id(request):
    """Add new key data"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = KeyForm()

    else:
        # POST data submitted; process data
        form = KeyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/k_Id.html', context)

def mobile(request):
    """Add information for a found mobile phone"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = phoneForm()

    else:
        # POST data submitted; process data
        form = phoneForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/mobile.html', context)


def laptop(request):
    """Add information for a laptop"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = laptopForm()

    else:
        # POST data submitted; process data
        form = laptopForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/laptop.html', context)

def nationalid_results(request):
    if request.method =="GET":
        IDNO = request.GET.get("idno")
        nationalid = National_Id.objects.filter(idno__contains=IDNO)

        context = {'IDNO': IDNO, 'nationalid': nationalid}

        if nationalid:
            for n in nationalid:
                if n.idno == IDNO:
                    return render(request, 'lostandfound/nationalid_results.html',
                        context)

    return render(request, 'lostandfound/nationalid_results.html')


@login_required
def search_NationalId(request):
    return render(request, 'lostandfound/search_NationalId.html')

@login_required
def search_student_Id(request):
    return render(request, 'lostandfound/search_student_Id.html')

def student_id_results(request):
    if request.method =="POST":
        ADMNO = request.POST["admno"]
        studentid = Student_Id.objects.filter(admno__contains=ADMNO)

        context = {'ADMNO': ADMNO, 'studentid': studentid}

        if studentid:

            for s in studentid:
                if s.admno == ADMNO:
                    return render(request, 'lostandfound/student_id_results.html',
                        context)

    return render(request, 'lostandfound/student_id_results.html')

@login_required
def Birth_Cert(request):
    return render(request, 'lostandfound/Birth_Cert.html')

def birth_results(request):
    if request.method =="POST":
        FNAME = request.POST["fname"]
        LNAME = request.POST["lname"]
        FNAME = FNAME.lower()
        LNAME = LNAME.lower()
        birthcertificate = Birth_Certificate.objects.filter(fname__contains=FNAME)
        context = {'FNAME': FNAME, 'LNAME':LNAME, 'birthcertificate': birthcertificate}
        if birthcertificate:
            for b in birthcertificate:
                if b.lname == LNAME :
                    b.lname = b.lname.title()
                    b.fname = b.fname.title()
                    return render(request, 'lostandfound/birth_results.html',
                        context)
    return render(request, 'lostandfound/birth_results.html')

@login_required
def key_search(request):
    return render(request, 'lostandfound/key_search.html')

def key_results(request):
    keylist = Key.objects.all()

    context = {'keylist': keylist}

    return render(request, 'lostandfound/key_results.html', context)
@login_required
def phone_search(request):
    return render(request, 'lostandfound/phone_search.html')

def phone_results(request):
    if request.method =="POST":
        NAME = request.POST["name"]
        NAME = NAME.lower()
        mobiles = phone.objects.filter(name__contains=NAME)
        context = {'NAME': NAME, 'mobiles': mobiles}
        if mobiles:
            for mobile in mobiles:
                if mobile.name == NAME:
                    mobile.name = mobile.name.title()
                    return render(request, 'lostandfound/phone_results.html',
                        context)

    return render(request, 'lostandfound/phone_results.html')
@login_required
def laptop_search(request):
    return render(request, 'lostandfound/laptop_search.html')
def laptop_results(request):
    if request.method =="POST":
        NAME = request.POST["name"]
        NAME = NAME.lower()
        laps = lap.objects.filter(name__contains=NAME)
        context = {'NAME': NAME, 'laps': laps}
        if laps:
            for l in laps:
                if l.name == NAME:
                    l.name = l.name.title()
                    return render(request, 'lostandfound/laptop_results.html',
                        context)

    return render(request, 'lostandfound/laptop_results.html')

@login_required
def debit_search(request):
    return render(request, 'lostandfound/debit_search.html')

def debit_results(request):
    if request.method =="POST":
        NAME = request.POST["card_holder"]
        NAME = NAME.lower()
        debs = debitcard.objects.filter(card_holder__contains=NAME)

        context = {'NAME': NAME, 'debs': debs}
        if debs:
            for d in debs:
                if d.card_holder == NAME:
                    d.card_holder = d.card_holder.title()
                    return render(request, 'lostandfound/debit_results.html',
                        context)

    return render(request, 'lostandfound/debit_results.html')
@login_required
def exbook_search(request):
    return render(request, 'lostandfound/exbook_search.html')


def exbook_results(request):
    if request.method =="POST":
        NAME = request.POST["name"]
        NAME = NAME.lower()
        exs = ex_book.objects.filter(name__contains=NAME)

        context = {'NAME': NAME, 'exs': exs}
        if exs:
            for e in exs:
                if e.name == NAME:
                    e.name = e.name.title()
                    return render(request, 'lostandfound/exbook_results.html',
                        context)

    return render(request, 'lostandfound/exbook_results.html')
@login_required
def diary_search(request):
    return render(request, 'lostandfound/diary_search.html')


def diary_results(request):
    if request.method =="POST":
        NAME = request.POST["name"]
        NAME = NAME.lower()
        di = diary.objects.filter(name__contains=NAME)

        context = {'NAME': NAME, 'di': di}

        if di:
            for d in di:
                if d.name == NAME:
                    d.name = d.name.lower()
                    return render(request, 'lostandfound/diary_results.html',
                        context)

    return render(request, 'lostandfound/diary_results.html',
        context)


def d_Id(request):
    """Information for a new debit card"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = DebiForm()

    else:
        # POST data submitted; process data
        form = DebiForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/d_Id.html', context)

def eb_Id(request):
    """Information for a new exercise book"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = exbookForm()

    else:
        # POST data submitted; process data
        form = exbookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/eb_Id.html', context)


def dr_Id(request):
    """Diary Information"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = diaryform()

    else:
        # POST data submitted; process data
        form = diaryform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lostandfound:index')

    # Display a blank or illegal form
    context = {'form': form}
    return render(request, 'lostandfound/dr_Id.html', context)

def news_letter_user(request):
    if request.method == 'POST':
       email = request.POST.get('newsMail')
       if email:
        news_letter_user, 
        created = NewsletterUser.objects.get_or_create(email = email)
        if created:
           #optional: send a confirmation email or message
           #return JsonResponse({'success': True})
           pass
           return redirect('lostandfound:success')  #redirect to a success page
           #return render(request, 'your_template.html') #render the form template 
    return JsonResponse({'success': False})

def success(request):
    """Success page"""
    return render(request, 'lostandfound/success.html')


def report_page(request):
    """A page for report.html"""
    return render(request, 'lostandfound/index.html')

def reporting(request):
    """view function for reporting a lost item"""
    if request.method == 'POST':
        NAME = request.POST["name"]
        ADMNO = request.POST["admno"]
        PNO = request.POST["phone_no"]
        EMAIL = request.POST["email"]
        OTHER = request.POST["description"]
        rep = report.objects.create(name=NAME, admno=ADMNO, phone_no=PNO, email=EMAIL, description=OTHER)





    

