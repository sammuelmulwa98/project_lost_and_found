"""Define url patterns for lost and found"""

from django.urls import path

from . import views

from .views import news_letter_user  #newsletter

app_name = 'lostandfound'

urlpatterns=[
    # Home page
    path('', views.index, name = 'index'),
    # About Page
    path('about/', views.about, name = 'about'),
    # Path for adding a new national Id
    path('new_Id/', views.new_Id, name = 'new_Id'),
    # Path for a new student Id
    path('stud_Id/', views.stud_Id, name = 'stud_Id'),
    # Path for a new Birth Certificate
    path('b_Id/', views.b_Id, name = 'b_Id'),
    # Path for a new key
    path('k_Id/', views.k_Id, name = 'k_Id'),
    # Path for a found mobile phone
    path('mobile/', views.mobile, name = 'mobile'),
    # Path for a found laptop
    path('laptop/', views.laptop, name = 'laptop'),
    # Path for debit cards
    path('d_Id/', views.d_Id, name = 'd_Id'),
    # path for exercise books
    path('eb_Id/', views.eb_Id, name = 'eb_Id'),
    # Path for Diaries 
    path('dr_Id/', views.dr_Id, name = 'dr_Id'),
    # Path for a searchbar for searching for a national id
    path('search_NationalId/', views.search_NationalId, name = 'search_NationalId'),
    # Path for searching a national Id results
    path('nationalid_results/', views.nationalid_results, name = 'nationalid_results'),
    # Path for searching a Student id
    path('search_student_Id/', views.search_student_Id, name = 'search_student_Id'),
    # Path for student id results
    path('student_id_results/', views.student_id_results, name = 'student_id_results'),
    # Path for a Birth Certificate
    path('Birth_Cert/', views.Birth_Cert, name = 'Birth_Cert'),
    # Path for birth certificate results
    path('birth_results/', views.birth_results, name = 'birth_results'),
    # Path for key search 
    path('key_search/', views.key_search, name = 'key_search'),
    # Path for key search results
    path('key_results/', views.key_results, name = 'key_results'),
    # Path for phone searching
    path('phone_search/', views.phone_search, name = 'phone_search'),
    # Path for phone results
    path('phone_results/', views.phone_results, name = 'phone_results'),
    # Path for laptop searching
    path('laptop_search/', views.laptop_search, name = 'laptop_search'),
    # Path for laptop results
    path('laptop_results/', views.laptop_results, name = 'laptop_results'),
    # Path for debit cards search
    path('debit_search/', views.debit_search, name = 'debit_search'),
    # Path for debit cards results
    path('debit_results/', views.debit_results, name = 'debit_results'),
    # Path for exercise books search
    path('exbook_search/', views.exbook_search, name = 'exbook_search'),
    # Path for exercise books results
    path('exbook_results/', views.exbook_results, name = 'exbook_results'),
    # Path for searching a diary
    path('diary_search/', views.diary_search, name = 'diary_search'),
    # Path for diary search results
    path('diary_results/', views.diary_results, name = 'diary_results'),
    # Path for the newsletter
    path('news_letter_user/', views.news_letter_user, name = 'news_letter_user'),
    # Path for the success page
    path('success/', views.success, name = 'success'),
    # Path for report form
    path('report_page/', views.report_page, name = 'report_page'),
    path('reporting/', views.reporting, name = 'reporting'),

    ]
