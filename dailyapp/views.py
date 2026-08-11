from datetime import datetime

from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from dailyapp.forms import ContactForm, EmployerForm, CandidateForm, NotificationForm, PreferenceForm, ResumeForm
from dailyapp.models import Employer, Candidate, Add_notification, Preferences, Resume, Admin, Contact
from django.shortcuts import render, redirect


# Create your views here.
def index(request):
    return render(request, "index.html", {})


def new_post(request):
    return render(request, "new-post.html", {})



def contact(request):
    return render(request, "contact.html", {})


def job_post(request):
    return render(request, "job-post.html", {})


def send_message(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "contact.html", {"msg":"Contact Posted"})
    return render(request, "contact.html", {})


def employer(request):
    return render(request, "employer_regpage.html", {})


def employer_reg(request):
    if request.method == "POST":
        form = EmployerForm(request.POST, request.FILES)
        print(form.errors)
        email = request.POST.get("email", " ")
        if Employer.objects.filter(email=email).exists():
            return render(request, "employer_regpage.html", {"msg": "Email is Already Exist"})
        else:
            if form.is_valid():
                form.save()
                messages.success(request, "Successfully Registered!")
                return redirect("/employer_login")
            else:
                return render(request, "employer_regpage.html", {"msg": "No Data Post"})
    form = CandidateForm()
    return render(request, "employer_regpage.html", {"form": form})


def employer_login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        user = Employer.objects.filter(email=email, password=password)
        if user.exists():
            request.session['email'] = email
            return render(request, "employer_home.html", {"msg": email})
        else:
            return render(request, "employer_login.html", {"msg": "Invalid Data"})
    return render(request, "employer_login.html", {})


def employer_view(request):
    email = request.session["email"]
    employers = Employer.objects.get(email=email)
    print(employers)
    return render(request, "view_employer.html", {"employer": employers})


def employer_logout(request):
    request.session["email"] = ""
    del request.session["email"]
    return render(request, "employer_login.html", {})


def employer_is_login(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False


def employer_chpwd(request):
    email = request.session.get("email")
    if not email:
        return redirect('/employer_login')
    if employer_is_login(request):
        if request.method == 'POST':
            password = request.POST.get('password')
            newpassword = request.POST.get('newpassword')
            if password == newpassword:
                messages.error(request, "Your Old Password And New Password Are The Same.")
                return redirect('employer_chpwd')
            try:
                user = Employer.objects.get(email=email, password=password)
                user.password = newpassword
                user.save()
                messages.success(request, 'Successfully Password Changed.')
                return redirect('/employer_login')
            except Employer.DoesNotExist:
                messages.error(request, "Invalid Old Password.")
                return redirect('employer_chpwd')
        return render(request, "employer_chpwd.html", {"email":email})
    else:
        return redirect('/employer_login')


def employer_edit(request, id):
    employer = Employer.objects.get(id=id)
    return render(request, "employer_update.html", {"employer": employer})


def employer_update(request):
    if request.method == "POST":
        id = request.POST["id"]
        employers = Employer.objects.get(id=id)
        form = EmployerForm(request.POST, request.FILES, instance=employers)
        print(form.errors)
        if form.is_valid():
            form.save()
        return redirect("/employer_view")
    return render(request, "employer_update.html", {})


def employer_delete(request, id):
    employer = Employer.objects.get(id=id)
    employer.delete()
    return render(request, "employer_regpage.html", {})


def candidate(request):
    return render(request, "candidate_regpage.html", {})


def candidate_reg(request):
    if request.method == "POST":
        form = CandidateForm(request.POST, request.FILES)
        print(form.errors)
        email = request.POST.get("email", " ")
        if Candidate.objects.filter(email=email).exists():
            return render(request, "candidate_regpage.html", {"msg": "Email is Already Exist"})
        else:
            if form.is_valid():
                form.save()
                messages.success(request, "Successfully Registered!")
                return redirect("/candidate_login")
            else:
                return render(request, "candidate_regpage.html", {"msg": "No Data Post"})
    form = CandidateForm()
    return render(request, "candidate_regpage.html", {"form": form})

def candidate_login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        user = Candidate.objects.filter(email=email, password=password)
        if user.exists():
            request.session['email'] = email
            return render(request, "candidate_home.html", {"msg": email})
        else:
            return render(request, "candidate_login.html", {"msg": "Invalid Data"})
    return render(request, "candidate_login.html", {})


def candidate_view(request):
    email = request.session["email"]
    candidates = Candidate.objects.get(email=email)
    print(candidates)
    return render(request, "view_candidate.html", {"candidates": candidates})


def candidate_logout(request):
    request.session["email"] = ""
    del request.session["email"]
    return render(request, "candidate_login.html", {})


def candidate_is_login(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False

def candidate_chpwd(request):
    email = request.session.get("email")
    if not email:
        return redirect('/candidate_login')
    if candidate_is_login(request):
        if request.method == 'POST':
            password = request.POST.get('password')
            newpassword = request.POST.get('newpassword')
            if password == newpassword:
                messages.error(request, "Your Old Password And New Password Are The Same.")
                return redirect('candidate_chpwd')
            try:
                user = Candidate.objects.get(email=email, password=password)
                user.password = newpassword
                user.save()
                messages.success(request, 'Successfully Password Changed.')
                return redirect('/candidate_login')
            except Candidate.DoesNotExist:
                messages.error(request, "Invalid Old Password.")
                return redirect('candidate_chpwd')
        return render(request, "candidate_chpwd.html", {"email":email})
    else:
        return redirect('/candidate_login')

def candidate_edit(request, id):
    candidate = Candidate.objects.get(id=id)
    return render(request, "candidate_update.html", {"candidate": candidate})


def candidate_update(request):
    if request.method == "POST":
        id = request.POST["id"]
        candidates = Candidate.objects.get(id=id)
        form = CandidateForm(request.POST, request.FILES, instance=candidates)
        print(form.errors)
        if form.is_valid():
            form.save()
        return redirect("/candidate_view")
    return render(request, "candidate_update.html", {})


def candidate_delete(request, id):
    candidate = Candidate.objects.get(id=id)
    candidate.delete()
    return render(request, "candidate_regpage.html", {})


def add_notification(request):
    email = request.session["email"]
    employer = Employer.objects.get(email=email)
    if request.method == "POST":
        form = NotificationForm(request.POST)
        print("hai", form.errors)
        if form.is_valid():
            form.save()
            return redirect("/notification_view")
    return render(request, "add_notification.html", {"employer": employer.id})


def notification_view(request):
    email = request.session["email"]
    employer = Employer.objects.get(email=email)
    notifications = Add_notification.objects.filter(employer_id=employer.id)
    return render(request, "view_notification.html", {"notifications": notifications})


def notification_edit(request, id):
    notifications = Add_notification.objects.get(id=id)
    return render(request, "notification_update.html", {"notifications": notifications})


def notification_update(request):
    global id
    email = request.session["email"]
    employer = Employer.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        notification = Add_notification.objects.get(id=id)
        notification = NotificationForm(request.POST, instance=notification)
        print(notification.errors)
        if notification.is_valid():
            notification.save()
            notification = Add_notification.objects.filter(employer_id=employer.id)
        return redirect("/notification_view")
    return render(request, "notification_update.html", {"id": id})


def notification_delete(request, id):
    notification = Add_notification.objects.get(id=id)
    notification.delete()
    return render(request, "view_notification.html", {})


def set_preferences(request):
    email = request.session["email"]
    candidate = Candidate.objects.get(email=email)
    if request.method == "POST":
        form = PreferenceForm(request.POST)
        print("hai", form.errors)
        if form.is_valid():
            form.save()
            return redirect("/view_preference")
    return render(request, "set_preference.html", {"id": candidate.id})


def view_preference(request):
    email = request.session['email']
    candidate = Candidate.objects.get(email=email)
    preferences = Preferences.objects.filter(candidate_id=candidate.id)
    print("hai")
    return render(request, "view_preference.html", {"preferences": preferences})


def preference_edit(request, id):
    preferences = Preferences.objects.get(id=id)
    return render(request, "preference_update.html", {"preferences": preferences})


def preference_update(request):
    global id
    email = request.session["email"]
    candidate = Candidate.objects.get(email=email)
    if request.method == "POST":
        id = request.POST["id"]
        preference = Preferences.objects.get(id=id)
        form = PreferenceForm(request.POST, instance=preference)
        print(form.errors)
        if form.is_valid():
            form.save()
            preferences = Preferences.objects.filter(candidate_id=candidate.id)
            return render(request, "view_preference.html", {"preferences": preferences})
    return render(request, "preference_update.html", {"id": id})


def preference_delete(request, id):
    preference = Preferences.objects.get(id=id)
    preference.delete()
    return redirect("/view_preference")


def view_notifications(request):
    notifications = Add_notification.objects.all()
    email = request.session.get("email")
    candidate = Candidate.objects.get(email=email)

    # Get all applied job IDs by the current candidate
    applied_jobs = Resume.objects.filter(person=candidate).values_list('notification_id', flat=True)

    return render(request, "notifications.html", {
        "notifications": notifications,
        "applied_jobs": applied_jobs,
        "today": timezone.now().date(),
    })


def recomend(request):
    email = request.session["email"]
    canid = Candidate.objects.get(email=email)

    # Get preferences for the logged-in candidate
    pref = Preferences.objects.filter(candidate=canid)

    skills = []
    cities = []

    # Collect all skills and cities from preferences
    for p in pref:
        skills.extend(p.technologies.split(","))
        cities.append(p.city)

    # Get today's date
    today_date = timezone.now().date()

    # Filter Add_notification to match any skills, city, and future interview dates
    recomend = Add_notification.objects.filter(
        city__in=cities,
        interview_date__gt=today_date  # Filter to only show future interviews
    ).filter(
        Q(skills_required__iregex=r'(' + '|'.join(skills) + ')')
    )

    return render(request, "recomend.html", {"recomend": recomend})

def walkin(request):
    email = request.session["email"]
    candidate = Candidate.objects.get(email=email)
    recomend = Add_notification.objects.filter(interview_date=datetime.today().date())

    # Get list of applied job IDs for this candidate
    applied_jobs = Resume.objects.filter(person=candidate).values_list('notification_id_id', flat=True)

    return render(request, "walkins.html", {"recomend": recomend, "applied_jobs": applied_jobs})

def resume_upload(request):
    email = request.session["email"]
    candidate = Candidate.objects.get(email=email)
    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES)
        print("hai", form.errors)
        if form.is_valid():
            form.save()
            return render(request, "resume.html", {"candidate": candidate.id})
    return render(request, "resume.html", {"candidate": candidate.id})

def applyjob(request, id):
    email = request.session["email"]
    candidate = Candidate.objects.get(email=email)
    notification = Add_notification.objects.get(id=id)

    if request.method == 'POST':
        resume_form = ResumeForm(request.POST, request.FILES)

        # Get the uploaded file
        uploaded_file = request.FILES.get('resume')

        # Check for valid file type
        if uploaded_file:
            allowed_types = [
                'application/pdf',
                'application/msword',
                'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            ]
            if uploaded_file.content_type not in allowed_types:
                return render(request, "apply_job.html", {
                    "msg": "Only PDF and Word files are allowed!",
                    "id": notification.id,
                    "candidate": candidate.id
                })

        if resume_form.is_valid():
            resume = resume_form.save(commit=False)
            resume.person = candidate
            resume.notification_id = notification
            resume.save()
            return redirect("/apply_display")

    return render(request, "apply_job.html", {
        "id": notification.id,
        "candidate": candidate.id
    })

def apply_display(request):
    email = request.session['email']
    person = Candidate.objects.get(email=email)
    resumes = Resume.objects.filter(person_id=person.id)
    return render(request, "application_applied.html", {"apply": resumes})


def job_applied(request, id):
    candatelist = Resume.objects.filter(notification_id=id)
    return render(request, "job_applied.html", {"applied": candatelist})


def job_approve(request, applied_id):
    approve = Resume.objects.get(id=applied_id)
    approve.job_status = 1
    approve.save()
    return redirect('/notification_view')


def job_reject(request, applied_id):
    reject = Resume.objects.get(id=applied_id)
    reject.job_status = 2
    reject.save()
    return redirect('/notification_view')

def unknown(request):
    return render(request,"candidate_home.html",{})


def empunknown(request):
    return render(request,"employer_home.html",{})


def admin_login(request):
    if request.method == 'POST':
        email = request.POST["email"]
        password = request.POST["password"]
        login = Admin.objects.filter(email=email, password=password)
        if login.exists():
            request.session["email"] = email
            return render(request, "admin_home.html", {"msg": "Login Successful"})
        else:
            return render(request, "admin_login.html", {"msg": "Email And Password Does Not Match"})
    return render(request, "admin_login.html", {})

def admin_home(request):
    return render(request, "admin_home.html", {})

def view_employers(request):
    employers = Employer.objects.all()
    return render(request, "view_employers.html", {"employers": employers})

def admin_employer_delete(request, id):
    employers = Employer.objects.get(id=id)
    employers.delete()
    return render(request, "view_employers.html", {})

def view_candidates(request):
    candidates = Candidate.objects.all()
    return render(request, "view_candidates.html", {"candidates": candidates})

def admin_candidates_delete(request, id):
    candidates = Candidate.objects.get(id=id)
    candidates.delete()
    return render(request, "view_candidates.html", {})

def admin_is_login(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False


def admin_change_password(request):
    email = request.session.get("email")
    if not email:
        return redirect('/admin_login')
    if admin_is_login(request):
        if request.method == 'POST':
            password = request.POST.get('password')
            newpassword = request.POST.get('newpassword')
            if password == newpassword:
                messages.error(request, "Your Old Password And New Password Are The Same.")
                return redirect('admin_change_password')
            try:
                user = Admin.objects.get(email=email, password=password)
                user.password = newpassword
                user.save()
                messages.success(request, 'Successfully Password Changed.')
                return redirect('/admin_login')
            except Admin.DoesNotExist:

                messages.error(request, "Invalid Old Password.")
                return redirect('admin_change_password')
        return render(request, "admin_change_password.html", {"email":email})
    else:
        return redirect('/admin_login')


def admin_logout(request):
    return render(request, "admin_login.html", {})

def admin_view_contacts(request):
    contacts = Contact.objects.all()
    return render(request, "admin_view_contacts.html", {"contacts": contacts})

def admin_view_notifications(request):
    notifications = Add_notification.objects.all()
    return render(request, "admin_view_notifications.html", {"notifications": notifications})

def admin_view_applications(request):
    applications = Resume.objects.all()
    return render(request, "admin_view_applications.html", {"applications": applications})
