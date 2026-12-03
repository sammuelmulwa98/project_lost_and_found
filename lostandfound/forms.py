from django import forms
from .models import National_Id, Student_Id, Birth_Certificate, Key, phone, lap, debitcard, ex_book, diary

class NationForm(forms.ModelForm):
    class Meta:
        model = National_Id
        fields = ['pic','idno', 'fname', 'lname','location']
        labels = {'pic': 'ID image', 'fname':'First Name',
                  'lname':'Last Name', 'idno':'ID number'}


class StudentForm(forms.ModelForm):
    """A form uploading a student Id"""
    class Meta:
        model = Student_Id
        fields = ['pic','admno', 'fname', 'lname', 'location']
        labels = {'pic':'ID image','fname':'First Name',
                  'lname':'Last Name',
                  'admno':'Admission Number'}


        
        
class BcertForm(forms.ModelForm):
    """A from for uploading birth certificate data"""
    class Meta:
        model = Birth_Certificate
        fields = ['pic','fname', 'lname', 'entry_no', 'location']
        labels = {'pic': 'Birth Ceritficate','fname':'First Name',
                  'lname':'Last Name',
                  'entry_no': 'Entry Number'}



class KeyForm(forms.ModelForm):
    """A form for uploading key data"""
    class Meta:
        model = Key
        fields = ['pic', 'description', 'location']
        labels = {'pic': 'Key Image'}
        widgets = {'description': forms.Textarea(attrs={'cols':80})}


class phoneForm(forms.ModelForm):
    """A form for inserting data for phone"""
    class Meta:
        model = phone
        fields = ['name', 'pic', 'description', 'location']
        labels = {'pic':'Gadget Image'}
        widgets = {'description': forms.Textarea(attrs={'cols':80})}

class laptopForm(forms.ModelForm):
    """A form for inserting data for laptop"""
    class Meta:
        model = lap
        fields = ['name', 'pic', 'description', 'location']
        labels = {'pic':'Gadget Image'}
        widgets = {'description': forms.Textarea(attrs={'cols':80})}
    

class DebiForm(forms.ModelForm):
    """A form for uploading debit card data"""
    class Meta:
        model = debitcard
        fields = '__all__'
        labels = {'bank_name':'Bank Name', 'card_holder':'Card Holder Name',
                  'card_no':'Card Number'}

class exbookForm(forms.ModelForm):
    """A form for inserting exercise book data"""
    class Meta:
        model = ex_book
        fields = '__all__'
        labels = {'admno':'Admission Number', 'pic':'Picture'}

class diaryform(forms.ModelForm):
    """lost diary form data"""
    class Meta:
        model = diary
        fields = '__all__'
        labels = {'pic':'Picture'}
        

    
