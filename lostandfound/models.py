from django.db import models

class Item(models.Model):
    #Displays Items for selection purposes
    ItemType = models.IntegerChoices('ItemType', 'Documents, Keys, Electronics')

    item = models.IntegerField(blank = True, choices=ItemType.choices)

    def __str__(self):
        """Return the list of items"""
        return self.item


#class Document(models.Model):
 #   DocumentType = models.IntegerChoices('DocumentType','National ID, Student ID, Birth Certificate')

  #  document = models.IntegerField(blank=True, choices = DocumentType.choices, max_length = 10)
    
   # class Meta:
    #    verbose_name_plural = 'documents'
        

    #def __str__(self):
     #   return self.document

    
class Document(models.Model):
    """A list class representation of all the documents"""
    class DocumentTypes(models.IntegerChoices):
        NATIONAL_ID=1
        STUDENT_ID=2
        BIRTH_CERTIFICATE=3

    document = models.IntegerField(choices=DocumentTypes.choices)

    class Meta:
        verbose_name_plural = 'documents'

    def __str__(self):
        return self.document


class National_Id(models.Model):
    """A class for National Id"""
    idno = models.CharField(max_length = 8)
    fname = models.CharField(max_length = 30)
    lname = models.CharField(default ='',max_length = 30)
    location = models.CharField(max_length = 50)
    pic = models.ImageField(upload_to = 'national', blank = True, max_length = 100)
    date_found = models.DateTimeField(auto_now_add = True)
    date_cleared = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.idno

class Student_Id(models.Model):
    """A class for student Id"""
    admno = models.CharField(max_length = 15)
    fname = models.CharField(max_length = 30)
    lname = models.CharField(default='',max_length = 30)
    location = models.CharField(max_length = 50)
    pic = models.ImageField(upload_to = 'student', blank = False ,max_length = 100)
    date_found = models.DateTimeField(auto_now_add = True)
    date_cleared = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.admno

class Birth_Certificate(models.Model):
    """A class for Birth_Certificate"""
    fname = models.CharField(max_length = 30)
    lname = models.CharField(max_length = 30, default = '')
    entry_no = models.CharField(max_length = 15)
    location = models.CharField(max_length = 30, blank = False )
    pic = models.ImageField(upload_to = 'certificate', blank = False , max_length = 100)
    date_found = models.DateTimeField(auto_now_add = True)
    date_cleared = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.entry_no

class Key(models.Model):
     pic = models.ImageField(upload_to = 'keys', blank = False ,max_length = 100)
     description = models.TextField(default = '')
     location = models.CharField(max_length = 50)
     date_found = models.DateTimeField(auto_now_add = True)
     date_cleared = models.DateTimeField(auto_now = True)

     def __str__(self):
        return str(self.pic)

class phone(models.Model):
     name = models.CharField(max_length = 50)
     pic = models.ImageField(upload_to = 'phones', blank = False ,max_length = 100)
     description = models.TextField(default = '')
     location = models.CharField(max_length = 50)
     date_found = models.DateTimeField(auto_now_add = True)
     date_cleared = models.DateTimeField(auto_now = True)

     def __str__(self):
        return str(self.pic)

class lap(models.Model):
     name = models.CharField(max_length = 50)
     pic = models.ImageField(upload_to = 'laptop', blank = False ,max_length = 100)
     description = models.TextField(default = '')
     location = models.CharField(max_length = 50)
     date_found = models.DateTimeField(auto_now_add = True)
     date_cleared = models.DateTimeField(auto_now = True)

     def __str__(self):
        return str(self.pic)

class debitcard(models.Model):
    bank_name = models.CharField(max_length = 50)
    card_holder = models.CharField(max_length = 30, default = '')
    card_no = models.CharField(max_length = 20, default = '')
    location = models.CharField(max_length = 50, default = '')

    def __str__(self):
        return self.card_holder

class ex_book(models.Model):
    name = models.CharField(max_length = 50)
    admno = models.CharField(max_length = 13, default = '')
    pic = models.ImageField(upload_to = 'ex_book', blank = False ,max_length = 100)
    location = models.CharField(max_length = 50, default = '')
    
    def __str__(self):
        return self.name


class diary(models.Model):
    name = models.CharField(max_length = 50)
    pic = models.ImageField(upload_to = 'diary', blank = False ,max_length = 100)
    location = models.CharField(max_length = 50, default = '')

    def __str__(self):
        return self.name
    
class NewsletterUser(models.Model):
    email = models.EmailField(unique = True)

    date_added = models.DateTimeField(auto_now_add = True)

    def __str__(self):
       return self.email

class Newsletter(models.Model):
    EMAIL_STATUS_CHOICE = (
        ('Draft','Draft'),
        ('Published','Published')
    )       

    subject = models.CharField(max_length = 255)
    body = models.TextField()
    recipients = models.ManyToManyField(NewsletterUser)
    status = models.CharField(max_length = 10, choices = EMAIL_STATUS_CHOICE)
    created = models.DateTimeField(auto_now_add = True)
    updated = models.DateTimeField(auto_now_add = True)

    def __str__(self):
       return self.subject


class report(models.Model):
    name = models.CharField(max_length = 50)
    admno = models.CharField(max_length = 15)
    phone_no = models.CharField(max_length = 10)
    email = models.EmailField(max_length = 60)
    description = models.TextField(default = '')

    def __str__(self):
        return self.email
