from django.contrib import admin

from .models import Item, Document, National_Id, Student_Id, Birth_Certificate, Key, phone, lap, debitcard, ex_book, diary

from .models import NewsletterUser, Newsletter, report

# Register your models here.
admin.site.register(Item)
admin.site.register(Document)
admin.site.register(National_Id)
admin.site.register(Student_Id)
admin.site.register(Birth_Certificate)
admin.site.register(Key)
admin.site.register(phone)
admin.site.register(lap)
admin.site.register(debitcard)
admin.site.register(ex_book)
admin.site.register(diary)
admin.site.register(report)

admin.site.register(NewsletterUser)
admin.site.register(Newsletter)
