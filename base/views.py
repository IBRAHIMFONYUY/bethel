from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import User, Student
# Create your views here.
import random


    

def index(request):
    colors=['red', 'blue', 'green', 'orange', 'brown', 'gray', 'yellow']
    color_choice=random.choice(colors)
    
    
    return render(request, 'index.html', {'bg':color_choice})

def create_user(request):
    if request.method == 'POST':
        data=request.POST
        username=data.get('username')
        first_name=data.get('first_name')
        last_name=data.get('last_name')
        email=data.get('email')
        phone=data.get('phone')
        password=data.get('password')
        password2=data.get('confirmPassword"')
        try:
            if password == password2:
                if User.objects.filter(email=email, username=username).exists():
                    messages.error(request, 'Username or Email already used')
                    return redirect('home')
                else:
                    user=User.objects.create(username=username, first_name=first_name, last_name=last_name, email=email, phone=phone, password=password)
                    if(user):
                        login(request, user)
                        messages.success(request, 'Account created Successfully')  
                        return redirect('home')
                    else:
                        messages.error(request, 'An error occured')
                        return redirect('home')
            return redirect('home')
        except Exception as e:
            messages.error(request, str(e))
            return redirect('home')
    return render(request, 'index.html')

def create_student(request):
    
    if request.method == 'POST':
        data=request.POS
        first_name=data.get('studentFirstName')
        last_name=data.get('studentLastName')
        parent=data.get('parentName')
        email=data.get('parentEmail')
        phone=data.get('parentPhone')
        dob=data.get('dateOfBirth')
        address=data.get('address')
        grade=data.get('grade')
        
        try:
                    student=Student.objects.create(
                        first_name=first_name,
                        last_name=last_name,
                        parent_email=email,
                        parent_phonephone=phone,
                        parent_name=parent,
                        dob=dob,
                        address=address,
                        grade=grade
                        )
                    if(student):
                        student.save()
                        messages.success(request, 'Student added successfully')  
                        return redirect('home')
                    else:
                        messages.error(request, 'An error occured')
                        return redirect('home')
            
        except Exception as e:
            messages.error(request, str(e))
            return redirect('home')
    return render(request, 'index.html')

def login_user(request):
    if request.method == 'POST':
        data=request.POST
        username=data.get('username')
        password=data.get('password')
        
        try:
            User.objects.get(username=username, password=password)
        except:
            messages.error(request, "account not found")
            return redirect(request, 'home.html')
        user=authenticate(username=username, password=password)
        if (user and user is not None):
            login(request, user)
            messages.success(request, 'Login successfully') 
            return redirect(request, 'home.html')
        else:
            messages.error(request, 'An error occured')
            return redirect('home')
    return render(request, 'index.html')

def logout_user(request):
    logout(request)
    return redirect('home')
            
            
        
    
            
                
        
        
    







