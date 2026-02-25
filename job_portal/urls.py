from django.urls import path
from .views import *
urlpatterns = [  
    path('home/',homepage, name='home' ),
    path('',loginPage, name='login' ),
    path('signup/',signupPage, name='signup' ),
    path('logout/',logoutPage, name='logout' ),
    path('change-password/',changepass, name='changepass' ),


    path('profile/',profilePage, name='profile' ),
    path('update_profile/',updateprofile, name='update_profile' ),

    path('job/',jobPage, name='job' ),
    path('addjob/',addjobPage, name='addjob' ),
    path('editjob/<int:id>/',editjobPage, name='editjob' ),
    path('deletejob/<int:id>/',deletejobPage, name='deletejob' ),

    path('apply/',applyPage, name='apply' ),
    path('addapply/<int:id>/',addapplyPage, name='addapply' ),
    path('editapply/',editapplyPage, name='editapply' ),
    path('deleteapply/',deleteapply, name='deleteapply' ),

    path('status/<int:id>/',statuschange, name='status' ),

    path('applicant-list/<int:id>/',applicantPage, name='applicantPage' ),



]
