from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count
from .models import Profile, Scheme,Application,Complaint
from .models import UserRole
from main.models import UserRole
import joblib
import os
from django.conf import settings

# Load AI model
model_path = os.path.join(settings.BASE_DIR, 'scheme_model.pkl')
model = joblib.load(model_path)

def home(request):
    return render(request, 'home.html')

def register(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']

        # Government details
        department = request.POST.get('department')
        employee_id = request.POST.get('employee_id')
        office_name = request.POST.get('office_name')
        designation = request.POST.get('designation')
        gov_code = request.POST.get('gov_code')

        # Username check
        if User.objects.filter(username=username).exists():

            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        # Email check
        if User.objects.filter(email=email).exists():

            return render(request, 'register.html', {
                'error': 'Email already exists'
            })

        # Government verification
        if role == "gov":

            # Secret code validation
            if gov_code != "GOV123":

                return render(request, 'register.html', {
                    'error': 'Invalid Government Secret Code'
                })

            # Required government details
            if not department or not employee_id or not office_name or not designation:

                return render(request, 'register.html', {
                    'error': 'Please fill all government details'
                })

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Save role
        UserRole.objects.create(
            user=user,
            role=role
        )

        return redirect('login')

    return render(request, 'register.html')

# def user_login(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         password = request.POST['password']

#         user = authenticate(request, username=username, password=password)

#         if user:
#             login(request, user)

#             role = UserRole.objects.get(user=user).role

#             if role == 'user':
#                 return redirect('user_dashboard')
#             elif role == 'gov':
#                 return redirect('gov_dashboard')
#             elif role == 'admin':
#                 return redirect('admin_dashboard')

#     return render(request, 'login.html')

def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        # Check user exists
        try:
            user_obj = User.objects.get(username=username)

            # Check active status
            if not user_obj.is_active:
                return render(request, 'login.html', {
                    'error': 'Your account is deactivated or removed'
                })

        except User.DoesNotExist:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

        # Authenticate
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            # Get role safely
            role_obj = UserRole.objects.filter(user=user).first()

            if not role_obj:
                return render(request, 'login.html', {
                    'error': 'Role not assigned to this account'
                })

            login(request, user)

            role = role_obj.role

            if role == 'user':
                return redirect('user_dashboard')

            elif role == 'gov':
                return redirect('gov_dashboard')

            elif role == 'admin':
                return redirect('admin_dashboard')

        else:

            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')

# Logout
def user_logout(request):
    logout(request)
    return redirect('login')


# Dashboards
def user_dashboard(request):
    return render(request, 'user_dashboard.html')

def gov_dashboard(request):
    return render(request, 'gov_dashboard.html')

def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


   # 👈 view name = profile
def profile(request):

    # Create profile if not exists
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        # Basic Details
        profile.name = request.POST.get('name')
        profile.age = request.POST.get('age') or 0
        profile.income = request.POST.get('income') or 0
        profile.location = request.POST.get('location')
        profile.phone = request.POST.get('phone')
        profile.aadhaar = request.POST.get('aadhaar')
        profile.occupation = request.POST.get('occupation')

        # Farmer Details
        land_size = request.POST.get('land_size')

        try:
            profile.land_size = float(land_size) if land_size else 0
        except ValueError:
            profile.land_size = 0

        profile.crop_type = request.POST.get('crop_type')

        # Student Details
        profile.education_level = request.POST.get('education_level')
        profile.institution = request.POST.get('institution')

        # Employee Details
        profile.company_name = request.POST.get('company_name')

        salary = request.POST.get('salary')

        try:
            profile.salary = int(salary) if salary else 0
        except ValueError:
            profile.salary = 0

        # Business Details
        profile.business_name = request.POST.get('business_name')
        profile.business_type = request.POST.get('business_type')

        # Save Profile
        profile.save()

        return redirect('view_profile')

    return render(request, 'profile.html', {
        'profile': profile
    })

def view_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'view_profile.html', {'profile': profile})

# 🔹 Edit Profile (separate page)
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile.name = request.POST.get('name')
        profile.age = request.POST.get('age')
        profile.income = request.POST.get('income')
        profile.location = request.POST.get('location')
        profile.phone = request.POST.get('phone')
        profile.aadhaar = request.POST.get('aadhaar')
        profile.occupation = request.POST.get('occupation')

        # Farmer
         
        profile.crop_type = request.POST.get('crop_type')

        # Student
        profile.education_level = request.POST.get('education_level')
        profile.institution = request.POST.get('institution')

        # Employee
        profile.company_name = request.POST.get('company_name')
        profile.salary = request.POST.get('salary') or None

        # Business
        profile.business_name = request.POST.get('business_name')
        profile.business_type = request.POST.get('business_type')

        profile.save()
        return redirect('view_profile')

    return render(request, 'edit_profile.html', {'profile': profile})

def view_schemes(request):
    schemes = Scheme.objects.all()
    return render(request, 'view_schemes.html', {'schemes': schemes})


# ---------------- ADD SCHEME ----------------
def add_scheme(request):

    if request.method == "POST":

        Scheme.objects.create(

            name=request.POST.get('name'),
            description=request.POST.get('description'),

            min_age=request.POST.get('min_age'),
            max_income=request.POST.get('max_income'),

            category=request.POST.get('category'),

            min_land_size=request.POST.get('min_land_size') or None,
            education_level=request.POST.get('education_level'),
            min_salary=request.POST.get('min_salary') or None,
            business_type=request.POST.get('business_type'),

            # NEW
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date')
        )

        return redirect('add_scheme')

    schemes = Scheme.objects.all()

    return render(request, 'add_scheme.html', {
        'schemes': schemes
    })


# ---------------- EDIT SCHEME ----------------
def edit_scheme(request, id):

    scheme = get_object_or_404(Scheme, id=id)

    if request.method == "POST":

        scheme.name = request.POST.get('name')
        scheme.description = request.POST.get('description')

        scheme.min_age = request.POST.get('min_age') or None
        scheme.max_income = request.POST.get('max_income') or None

        # START DATE
        scheme.start_date = request.POST.get('start_date') or None

        # END DATE
        scheme.end_date = request.POST.get('end_date') or None

        scheme.category = request.POST.get('category')

        # Farmer
        scheme.min_land_size = (
            request.POST.get('min_land_size') or None
        )

        # Student
        scheme.education_level = (
            request.POST.get('education_level')
        )

        # Employee
        scheme.min_salary = (
            request.POST.get('min_salary') or None
        )

        # Business
        scheme.business_type = (
            request.POST.get('business_type')
        )

        scheme.save()

        return redirect('view_schemes')

    return render(request, 'edit_scheme.html', {
        'scheme': scheme
    })


# ---------------- DELETE SCHEME ----------------
def delete_scheme(request, id):
    scheme = Scheme.objects.get(id=id)
    scheme.delete()
    return redirect('view_schemes')


# ---------------- AI RECOMMENDATION ----------------




#--




# ================= AI SCHEME RECOMMENDATION =================



# def recommended_schemes(request):

#     # Get logged user profile
#     profile = Profile.objects.filter(user=request.user).first()

#     # If profile not found
#     if not profile:
#         return redirect('profile')

#     # Get all schemes
#     schemes = Scheme.objects.all()

#     recommended = []

#     # Convert category to number for AI model
#     def encode_category(cat):

#         categories = {
#             "Farmer": 0,
#             "Employee": 1,
#             "Student": 2,
#             "Business": 3
#         }

#         return categories.get(cat, 4)

#     # Check every scheme
#     for scheme in schemes:

#         # RULE-BASED ELIGIBILITY CHECK

#         age_match = profile.age >= scheme.min_age

#         income_match = profile.income <= scheme.max_income

#         occupation_match = (
#             profile.occupation.lower() ==
#             scheme.category.lower()
#         )

#         # If all conditions matched
#         if age_match and income_match and occupation_match:

#             # AI Features
#             features = [[
#                 profile.age or 0,
#                 profile.income or 0,
#                 profile.salary or 0,
#                 encode_category(profile.occupation),

#                 scheme.min_age or 0,
#                 scheme.max_income or 0,
#                 encode_category(scheme.category)
#             ]]

#             # AI prediction
#             prediction = model.predict(features)[0]

#             # Recommendation message
#             if prediction == 1:
#                 message = "Highly Recommended Scheme"
#             else:
#                 message = "Eligible Scheme"

#             recommended.append({
#                 'scheme': scheme,
#                 'message': message
#             })

#     return render(request, 'recommended.html', {
#         'recommended': recommended
#     })
    


def recommended_schemes(request):

    profile = Profile.objects.filter(user=request.user).first()

    if not profile:
        return redirect('profile')

    schemes = Scheme.objects.all()
    recommended = []

    def encode_category(cat):

        categories = {
            "Farmer": 0,
            "Employee": 1,
            "Student": 2,
            "Business": 3
        }

        return categories.get(cat, 4)

    # USER DETAILS
    user_age = profile.age or 0
    user_income = profile.income or 0
    user_salary = profile.salary or 0
    user_occupation = (profile.occupation or "").lower()

    # EXTRA PROFILE DETAILS
    user_land_size = profile.land_size or 0
    user_education = (profile.education_level or "").lower()
    user_business_type = (profile.business_type or "").lower()

    for scheme in schemes:

        scheme_min_age = scheme.min_age or 0
        scheme_max_income = scheme.max_income or 0
        scheme_category = (scheme.category or "").lower()

        # BASIC CHECKS
        age_match = user_age >= scheme_min_age
        income_match = user_income <= scheme_max_income
        occupation_match = user_occupation == scheme_category

        # CATEGORY BASED CHECKS
        extra_match = True

        # FARMER CHECK
        if scheme_category == "farmer":

            scheme_land = scheme.min_land_size or 0

            if user_land_size < scheme_land:
                extra_match = False

        # STUDENT CHECK
        elif scheme_category == "student":

            scheme_education = (scheme.education_level or "").lower()

            if scheme_education and user_education != scheme_education:
                extra_match = False

        # EMPLOYEE CHECK
        elif scheme_category == "employee":

            scheme_salary = scheme.min_salary or 0

            if user_salary < scheme_salary:
                extra_match = False

        # BUSINESS CHECK
        elif scheme_category == "business":

            scheme_business = (scheme.business_type or "").lower()

            if scheme_business and user_business_type != scheme_business:
                extra_match = False

        # FINAL MATCH
        if age_match and income_match and occupation_match and extra_match:

            features = [[
                user_age,
                user_income,
                user_salary,
                encode_category(profile.occupation),

                scheme_min_age,
                scheme_max_income,
                encode_category(scheme.category)
            ]]

            prediction = model.predict(features)[0]

            if prediction == 1:
                message = "Highly Recommended Scheme"
            else:
                message = "Eligible Scheme"

            already_applied = Application.objects.filter(
                user=request.user,
                scheme=scheme
            ).exists()

            recommended.append({
                'scheme': scheme,
                'message': message,
                'already_applied': already_applied
            })

    return render(request, 'recommended.html', {
        'recommended': recommended
    })

# ---------------- APPLY SCHEME ----------------

# def apply_scheme(request, id):

#     scheme = get_object_or_404(Scheme, id=id)

#     if request.method == "POST":

#         already_applied = Application.objects.filter(
#             user=request.user,
#             scheme=scheme
#         ).exists()

#         if not already_applied:

#             Application.objects.create(
#                 user=request.user,
#                 scheme=scheme,
#                 status="Pending"
#             )

#         return redirect('my_applications')

#     return redirect('recommended')


# # ---------------- MY APPLICATIONS ----------------

# def my_applications(request):

#     apps = Application.objects.filter(user=request.user)

#     return render(request, 'my_applications.html', {
#         'apps': apps
#     })

    


# def my_applications(request):
#     apps = Application.objects.filter(user=request.user)
#     return render(request, 'my_applications.html', {'apps': apps})

# def gov_applications(request):
#     apps = Application.objects.all()
#     return render(request, 'gov_applications.html', {'apps': apps})

# def approve_application(request, id):
#     app = Application.objects.get(id=id)
#     app.status = 'Approved'
#     app.save()
#     return redirect('gov_applications')

# def reject_application(request, id):
#     app = Application.objects.get(id=id)
#     app.status = 'Rejected'
#     app.save()
#     return redirect('gov_applications')

# def gov_reports(request):
#     total = Application.objects.count()
#     approved = Application.objects.filter(status='Approved').count()
#     rejected = Application.objects.filter(status='Rejected').count()
#     pending = Application.objects.filter(status='Pending').count()

#     return render(request, 'gov_reports.html', {
#         'total': total,
#         'approved': approved,
#         'rejected': rejected,
#         'pending': pending
#     })
# def scheme_report(request):
#     data = Application.objects.values('scheme__name').annotate(total=Count('id'))
#     return render(request, 'scheme_report.html', {'data': data})


def apply_scheme(request, id):
    scheme = get_object_or_404(Scheme, id=id)

    if request.method == "POST":
        return redirect('upload_certificate', id=scheme.id)

    return redirect('recommended')

def upload_certificate(request, id):
    scheme = get_object_or_404(Scheme, id=id)

    if request.method == "POST":
        certificate = request.FILES.get('certificate')

        if not certificate:
            return render(request, 'upload_certificate.html', {
                'scheme': scheme,
                'error': "Please upload income certificate"
            })

        # check duplicate application
        already_applied = Application.objects.filter(
            user=request.user,
            scheme=scheme
        ).exists()

        if not already_applied:
            Application.objects.create(
                user=request.user,
                scheme=scheme,
                income_certificate=certificate,
                status="Pending"
            )

        return redirect('my_applications')

    return render(request, 'upload_certificate.html', {'scheme': scheme})

def add_complaint(request):
    if request.method == "POST":
        subject = request.POST['subject']
        message = request.POST['message']

        Complaint.objects.create(
            user=request.user,
            subject=subject,
            message=message
        )

        return redirect('my_complaints')

    return render(request, 'add_complaint.html')

def my_complaints(request):
    complaints = Complaint.objects.filter(user=request.user)
    return render(request, 'my_complaints.html', {'complaints': complaints})

def admin_complaints(request):
    complaints = Complaint.objects.all()
    return render(request, 'admin_complaints.html', {'complaints': complaints})

def reply_complaint(request, id):
    complaint = Complaint.objects.get(id=id)

    if request.method == "POST":
        complaint.reply = request.POST['reply']
        complaint.save()
        return redirect('admin_complaints')

    return render(request, 'reply.html', {'complaint': complaint})

def about(request):
    return render(request, 'about.html')


# ---------------- ADMIN USERS ----------------
def admin_users(request):

    # show only public users
    users = User.objects.filter(
        is_superuser=False,
        is_staff=False
    ).order_by('-id')

    return render(request, 'admin_users.html', {
        'users': users
    })
def deactivate_user(request, id):

    user = get_object_or_404(User, id=id)

    user.is_active = False
    user.save()

    return redirect('admin_users')


def activate_user(request, id):

    user = get_object_or_404(User, id=id)

    user.is_active = True
    user.save()

    return redirect('admin_users')


def delete_user(request, id):

    user = get_object_or_404(User, id=id)

    user.delete()

    return redirect('admin_users')

def admin_view_schemes(request):

    schemes = Scheme.objects.all()

    return render(request, 'admin_view_schemes.html', {
        'schemes': schemes

    })

def my_applications(request):
    apps = Application.objects.filter(user=request.user).order_by('-id')
    return render(request, 'my_applications.html', {'apps': apps})
def gov_applications(request):
    apps = Application.objects.select_related('user', 'scheme').all().order_by('id')
    return render(request, 'gov_applications.html', {'apps': apps})
def approve_application(request, id):
    app = get_object_or_404(Application, id=id)
    app.status = 'Approved'
    app.save()
    return redirect('gov_applications')
def reject_application(request, id):
    app = get_object_or_404(Application, id=id)
    app.status = 'Rejected'
    app.save()
    return redirect('gov_applications')

def gov_reports(request):
    total = Application.objects.count()
    approved = Application.objects.filter(status='Approved').count()
    rejected = Application.objects.filter(status='Rejected').count()
    pending = Application.objects.filter(status='Pending').count()

    return render(request, 'gov_reports.html', {
        'total': total,
        'approved': approved,
        'rejected': rejected,
        'pending': pending
    })

def scheme_report(request):
    data = Application.objects.values('scheme__name').annotate(
        total=Count('id')
    ).order_by('-total')

    return render(request, 'scheme_report.html', {'data': data})