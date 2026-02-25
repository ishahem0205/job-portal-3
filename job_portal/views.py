from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from .models import *
from .forms import *
from django.db.models import Q
# Create your views here.

def homepage(request):
    return render(request, "master/home.html")


def signupPage(request):
    if request.method=="POST":
        full_name=request.POST.get('full_name')
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        user_types=request.POST.get('user_type')
        image=request.FILES.get('image')

        user_exist=CustomUser.objects.filter(username=username).exists()
        if user_exist:
            messages.warning(request, "Username Already Exist")
            return redirect('signup')
        if password==confirm_password:
            user=CustomUser.objects.create_user(
                full_name=full_name,
                username=username,
                email=email,
                password=password,
                user_types=user_types,
                dp=image,
            )
            if user:
                if user.user_types == "Seeker":
                    SeekerModel.objects.create(
                        user=user
                    )
                    messages.success(request, "Succesfully Seeker Profile Craeted")
                    return redirect('login')
                else:
                    RecruitersModel.objects.create(
                        user=user
                    )
                    messages.success(request, "Succesfully Recruiter Profile Craeted")
                    return redirect('login')
    return render(request, "auth/signup.html")

def loginPage(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Succesfully login")
            return redirect('home')
        messages.warning(request, 'Invalid Credentials')
        return redirect('login')
    return render(request, "auth/login.html")

def logoutPage(request):
    logout(request)
    return redirect('login')

def changepass(request):
    current=request.user
    if request.method=="POST":
        current_password=request.POST.get('current_password')
        new_password=request.POST.get('new_password')
        confirm_password=request.POST.get('confirm_password')

        if check_password(current_password, current.password):
            if new_password==confirm_password:
                current.set_password(new_password)
                current.save()
                update_session_auth_hash(request, current)
                messages.success(request, "Password Updated")
                return redirect('home')
    return render(request, "auth/changepass.html")

#---profile

def profilePage(request):
    user=request.user
    if user.user_types == "Seeker":
        data=SeekerModel.objects.get(user=user)
    else:
        data=RecruitersModel.objects.get(user=user)
    return render(request, 'profile/profile.html', {'data':data})

def updateprofile(request):
    current_user=request.user
    if current_user.user_types == "Seeker":
        seekers=SeekerModel.objects.get(user=current_user)
        form_data=SeekerForm(instance=seekers)
        if request.method=="POST":
            form_data=SeekerForm(request.POST, request.FILES, instance=seekers)
            if form_data.is_valid():
               form_data.save()
               return redirect('profile')
    else:
        recruiters=RecruitersModel.objects.get(user=current_user)
        form_data=RecruiterForm(instance=recruiters)
        if request.method=="POST":
            form_data=RecruiterForm(request.POST, request.FILES, instance=recruiters)
            if form_data.is_valid():
               form_data.save()
               return redirect('profile')          
    return render(request, "master/form.html", {'form_data':form_data})

#--job

def jobPage(request):
    search=request.GET.get('search')
    if search:
        data=JobModel.objects.filter(
            Q(title__icontains=search) |
            Q(category__icontains=search)
        )
        
    else:
        data=JobModel.objects.all()
    return render(request, 'job/job.html', {'data':data})

def addjobPage(request):
    current_user=request.user
    rec=RecruitersModel.objects.get(user=current_user)
    form_data=JobForm()
    if request.method=="POST":
        form_data=JobForm(request.POST)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            form_data.posted_by=rec
            form_data.save()
            return redirect('job')
    return render(request, 'master/form.html', {'form_data':form_data, 'title': "Post A Job"})

def editjobPage(request, id):
    data=JobModel.objects.get(id=id)
    form_data=JobForm(instance=data)
    if request.method=="POST":
        form_data=JobForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('job')
    return render(request, 'master/form.html', {'form_data':form_data ,'title': "Edit A Job"})


def deletejobPage(request, id):
    JobModel.objects.get(id=id).delete()
    return redirect('job')

#----apply

def applyPage(request):
    user=request.user
    if user.user_types == "Seeker":
        haha=SeekerModel.objects.get(user=user)
        data=ApplicationModel.objects.filter(apply_by=haha)
    else:
        data=ApplicationModel.objects.all()

    return render(request, 'apply/apply.html', {'data':data})

def addapplyPage(request, id):
    data=JobModel.objects.get(id=id)
    current_user=request.user
    sec=SeekerModel.objects.get(user=current_user)
    form_data=ApplyForm()
    if request.method=="POST":
        form_data=ApplyForm(request.POST, request.FILES)
        if form_data.is_valid():
            form_data=form_data.save(commit=False)
            form_data.apply_by=sec
            form_data.status="Pending"
            form_data.job=data
            form_data.save()
            return redirect('apply')
    return render(request, 'master/form.html', {'form_data':form_data, "title":"Applied on: ", 'data':data}) 
 #ekhane titile e je ta show krobo string akare ikhsi then oita oi form html e disi 
 # ebong data pass korsi karon oitay job model er job er tiitle er nam ase
 # logic hocche e fuction er under e jei context disi oitai form e dekhabe same form holeo  


def editapplyPage(request):
    return render(request, 'master/form.html')

def deleteapply(request):
    return redirect('apply')

#---status

def statuschange(request, id):
    data=ApplicationModel.objects.get(id=id)
    if data.status == "Pending":
        data.status = "Shortlisted"
    elif data.status == "Shortlisted":
        data.status = "Rejected"
    elif data.status == "Rejected":
        data.status = "Confirm"
    data.save()
    return redirect('apply')


#--ke ke apply korse

def applicantPage(request, id):
    # current_user=request.user
    # if current_user.user_types == "Employer":
    #     recruiter=RecruitersModel.objects.get(user=current_user)
    #     application_recive=ApplicationModel.objects.filter(job__posted_by=recruiter).select_related('apply_by', 'job')

    job_list=JobModel.objects.get(id=id)
    application_recive=ApplicationModel.objects.filter(job=job_list)
    return render (request, "apply/applicant.html", {'application_recive':application_recive})