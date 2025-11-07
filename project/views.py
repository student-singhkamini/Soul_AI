
from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.db import models


from .models import JournalEntry, MoodTracking
from django.contrib.auth.models import User

from django.utils import timezone
from .models import SurveyResponse







def mental_support_page(request):
    return render(request,'support.html')

@login_required(login_url='login')
def smartphone_test(request):
    questions_section3 = [
        "Do you feel anxious or uncomfortable if you cannot access your smartphone?",
        "Do you feel the need to use your smartphone more and more to get the same satisfaction?",
        "Do you lose track of time when using your smartphone?",
        "Do you feel irritable or restless when you are not using your smartphone?",
        "Have you tried to cut down on your smartphone usage but failed?",
    ]

    questions_section4 = [
        "Has your smartphone usage negatively affected your academic performance?",
        "Do you spend less time on physical activities or hobbies because of your smartphone usage?",
        "Do you find it difficult to concentrate on tasks because of frequent smartphone distractions?",
        "Have your relationships with friends and family been affected due to excessive smartphone use?",
    ]

    questions_section5 = [
        "Do you consider yourself addicted to your smartphone?",
        "How often do you use your smartphone as a means to escape from reality or problems?",
    ]

    if request.method == "POST":
        total_score = 0
        total_questions = len(questions_section3) + len(questions_section4) + len(questions_section5)

        # Combine all sections into one list for easy looping
        all_questions = questions_section3 + questions_section4 + questions_section5

        # Read each answer
        for i in range(1, total_questions + 1):
            ans = request.POST.get(f"q{i}")
            if ans == "yes":
                total_score += 1

        # Save result in DB (optional)
        from .models import MoodTracking
        MoodTracking.objects.create(
            user=request.user,
            mood=f"Smartphone Score: {total_score}/{total_questions}",
            date=timezone.now()
        )

        # Message to user
        messages.success(request, f"✅ Your smartphone dependency score is {total_score}/{total_questions}")
        return redirect("home")





    return render(request, "smartphone.html", {
        "questions_section3": questions_section3,
        "questions_section4": questions_section4,
        "questions_section5": questions_section5,
    })



def help_page(request):
    return render(request,'help.html')

@login_required(login_url='login')
def chat_page(request):
    return render(request,'chat.html')

def about_page(request):
    return render(request,'about.html')


def journal_page(request):
    if request.method == 'POST':
        content = request.POST.get('journalEntry', '').strip()
        mood = request.POST.get('mood', '').strip()

        if content:
            JournalEntry.objects.create(
                user=request.user if request.user.is_authenticated else None,
                mood=mood,
                content=content
            )
            messages.success(request, "Journal entry saved successfully!")
        else:
            messages.warning(request, "Journal entry cannot be empty.")

    journals = JournalEntry.objects.filter(user=request.user) if request.user.is_authenticated else []
    return render(request, 'journal.html', {'journals': journals})



@login_required(login_url='login')
def my_journal_entries(request):
    entries = JournalEntry.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "my_journal.html", {"entries": entries})

def guided_meditation(request):
    return render(request, 'guided_meditation.html')

def stress_management(request):
    return render(request, 'stress_management.html')

def daily_self_care(request):
    return render(request, 'daily_self_care.html')
def vision(request):
    return render(request, 'vision.html')
def mission(request):
    return render(request, 'mission.html')





# ... imports unchanged ...

def signup(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 == password2:
            if User.objects.filter(username=name).exists():
                messages.error(request, 'Name is already taken')
                return redirect('signup')
            if User.objects.filter(email=email).exists():
                messages.error(request, 'Email is already taken')
                return redirect('signup')

            user = User.objects.create_user(username=name, email=email, password=password1)
            user.save()
            login(request, user)
            # ⬇️ expire when the browser is closed
            request.session.set_expiry(0)
            request.session.modified = True
            return redirect('home')
        else:
            messages.error(request, 'Passwords do not match')
            return redirect('signup')
    return render(request, 'signup.html')


def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:  
            login(request, user)
            # ⬇️ expire when the browser is closed
            request.session.set_expiry(0)
            request.session.modified = True
            return redirect('home')
        else:
            messages.error(request, "Invalid email or password!")
            return redirect('login')

    return render(request, 'login.html')




def home(request):
    return render(request, 'home.html')


def logout_view(request):
    logout(request)
    return redirect('login') 

@login_required
def change_pass(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)  # keeps user logged in
            messages.success(request, "Password updated successfully!")
            return redirect("home")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, "change_pass.html", {"form": form})



# -----------------------------
# 📝 JOURNAL WRITING FUNCTIONALITY
# -----------------------------



@login_required(login_url='login')
def write_journal(request):
    """Allow user to write journal entries and save to MongoDB"""
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            JournalEntry.objects.create(user=request.user, content=content, date=timezone.now())
            messages.success(request, "Journal entry saved successfully!")
            return redirect("view_journal")
        else:
            messages.error(request, "Please write something before saving.")
    return render(request, "journal.html")


@login_required(login_url='login')
def view_journal(request):
    """Show all previous journal entries"""
    entries = JournalEntry.objects.filter(user=request.user).order_by("-date")
    return render(request, "journal_history.html", {"entries": entries})



def smartphone_survey(request):
    last_response = None
    if request.user.is_authenticated:
        last_response = SurveyResponse.objects.filter(user=request.user).last()

    if request.method == "POST":
        data = request.POST
        score_fields = [
            'anxious_without_phone', 'need_more_usage', 'lose_track_of_time',
            'irritable_without_phone', 'failed_to_cut_down',
            'affected_academics', 'less_physical_activity',
            'concentration_difficulty', 'relationship_issues',
            'consider_addicted', 'use_to_escape'
        ]
        total_score = sum(int(data.get(field, 0)) for field in score_fields)

        if total_score <= 15:
            addiction_level = "Low"
        elif total_score <= 25:
            addiction_level = "Moderate"
        elif total_score <= 35:
            addiction_level = "High"
        else:
            addiction_level = "Severe"

        SurveyResponse.objects.create(
            user=request.user,
            name=data.get("name"),
            email=data.get("email"),
            age=data.get("age"),
            gender=data.get("gender"),
            college=data.get("college"),
            anxious_without_phone=data.get("anxious_without_phone"),
            need_more_usage=data.get("need_more_usage"),
            lose_track_of_time=data.get("lose_track_of_time"),
            irritable_without_phone=data.get("irritable_without_phone"),
            failed_to_cut_down=data.get("failed_to_cut_down"),
            affected_academics=data.get("affected_academics"),
            less_physical_activity=data.get("less_physical_activity"),
            concentration_difficulty=data.get("concentration_difficulty"),
            relationship_issues=data.get("relationship_issues"),
            consider_addicted=data.get("consider_addicted"),
            use_to_escape=data.get("use_to_escape"),
            comments=data.get("comments"),
            total_score=total_score,
            addiction_level=addiction_level
        )

        return redirect("smartphone_survey")

    return render(request, "smartphone.html", {"last_response": last_response})




@login_required(login_url='login')
def view_results(request):
    responses = SurveyResponse.objects.filter(user=request.user).order_by('-submitted_at')
    return render(request, 'results.html', {'responses': responses})




