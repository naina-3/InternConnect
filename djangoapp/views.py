
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.db import transaction
from django.core.files.storage import default_storage

from .models import (
    Users,
    Company,
    Internship,
    Application,
    Skill,
    ApplicationSkill
)

from .forms import CompanyForm, InternshipForm, StudentProfileForm

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# ---------------- HOME PAGE ----------------

def home(request):
    return render(request, 'index lab2.html')


# ---------------- ROLE CHECKING ----------------

def check_role(request, role):

    if role == 'Admin' and request.user.is_superuser:
        return True

    return request.user.groups.filter(name=role).exists()


# ---------------- INTERNSHIPS PAGE ----------------

@login_required
def internships(request):

    is_admin = check_role(request, 'Admin')

    internship_list = Internship.objects.select_related(
        'company'
    ).all()

    if is_admin:

        applications = Application.objects.select_related(
            'user'
        ).all()

        student_list = Users.objects.select_related(
            'user'
        ).all()

        company_list = Company.objects.all()
        skill_list = Skill.objects.all()

        application_skill_list = ApplicationSkill.objects.select_related(
            'application',
            'skill'
        ).all()

    else:

        applications = Application.objects.filter(
            user=request.user
        ).select_related('user')

        student_list = Users.objects.none()
        company_list = Company.objects.none()
        skill_list = Skill.objects.none()
        application_skill_list = ApplicationSkill.objects.none()

    return render(request, 'internships lab2.html', {
        'is_admin': is_admin,
        'student_list': student_list,
        'company_list': company_list,
        'internship_list': internship_list,
        'applications': applications,
        'skill_list': skill_list,
        'application_skill_list': application_skill_list,
    })


# ---------------- APPLY FOR INTERNSHIP ----------------

@login_required
def apply(request):

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        course = request.POST.get('course', '').strip()
        internship = request.POST.get('internship', '').strip()

        resume = request.FILES.get('resume')

        if not all([name, email, course, internship]):

            messages.error(
                request,
                'Please fill in all compulsory fields.'
            )

            return render(request, 'apply lab2.html')

        if not resume:

            messages.error(
                request,
                'Please upload your resume before submitting the application.'
            )

            return render(request, 'apply lab2.html')

        Application.objects.create(
            user=request.user,
            name=name,
            email=email,
            phone=request.POST.get('phone', '').strip(),
            college=request.POST.get('college', '').strip(),
            course=course,
            internship=internship,
            mode=request.POST.get('mode', ''),
            skills=request.POST.get('skills', '').strip(),
            resume=resume
        )

        messages.success(
            request,
            'Application submitted successfully!'
        )

        return redirect('internships')

    return render(request, 'apply lab2.html')


# ---------------- EDIT APPLICATION - ADMIN ONLY ----------------

@login_required
def edit_application(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    application = get_object_or_404(Application, id=id)

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        course = request.POST.get('course', '').strip()
        internship = request.POST.get('internship', '').strip()

        if not all([name, email, course, internship]):

            messages.error(
                request,
                'Please fill in all compulsory fields.'
            )

            return render(request, 'apply lab2.html', {
                'application': application
            })

        application.name = name
        application.email = email
        application.phone = request.POST.get('phone', '').strip()
        application.college = request.POST.get('college', '').strip()
        application.course = course
        application.internship = internship
        application.mode = request.POST.get('mode', '')
        application.skills = request.POST.get('skills', '').strip()

        new_resume = request.FILES.get('resume')

        if new_resume:
            application.resume = new_resume

        if not application.resume:

            messages.error(
                request,
                'Please upload a resume before updating this application.'
            )

            return render(request, 'apply lab2.html', {
                'application': application
            })

        application.save()

        messages.success(
            request,
            'Application updated successfully!'
        )

        return redirect('internships')

    return render(request, 'apply lab2.html', {
        'application': application
    })


# ---------------- DELETE APPLICATION - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_application(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    application = get_object_or_404(Application, id=id)

    if application.resume:
        application.resume.delete(save=False)

    application.delete()

    messages.success(
        request,
        'Application deleted successfully!'
    )

    return redirect('internships')


# ---------------- EDIT USER PROFILE - ADMIN ONLY ----------------

@login_required
def edit_student(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    student = get_object_or_404(Users, id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name', '').strip()
        student.email = request.POST.get('email', '').strip()
        student.phone = request.POST.get('phone', '').strip()
        student.college = request.POST.get('college', '').strip()
        student.course = request.POST.get('course', '').strip()

        if not all([
            student.name,
            student.email,
            student.phone,
            student.college,
            student.course
        ]):

            messages.error(
                request,
                'Please fill in all fields.'
            )

        else:

            student.save()

            messages.success(
                request,
                'User details updated successfully!'
            )

            return redirect('internships')

    return render(request, 'edit_student.html', {
        'student': student
    })


# ---------------- DELETE USER PROFILE - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_student(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    student = get_object_or_404(Users, id=id)

    student.delete()

    messages.success(
        request,
        'User profile deleted successfully!'
    )

    return redirect('internships')


# ---------------- EDIT COMPANY - ADMIN ONLY ----------------

@login_required
def edit_company(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    company = get_object_or_404(Company, id=id)

    if request.method == 'POST':

        form = CompanyForm(
            request.POST,
            instance=company
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Company details updated successfully!'
            )

            return redirect('internships')

    else:

        form = CompanyForm(instance=company)

    return render(request, 'edit_company.html', {
        'form': form,
        'company': company
    })


# ---------------- DELETE COMPANY - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_company(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    company = get_object_or_404(Company, id=id)

    company.delete()

    messages.success(
        request,
        'Company deleted successfully!'
    )

    return redirect('internships')


# ---------------- EDIT INTERNSHIP - ADMIN ONLY ----------------

@login_required
def edit_internship(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    internship = get_object_or_404(Internship, id=id)

    if request.method == 'POST':

        form = InternshipForm(
            request.POST,
            instance=internship
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Internship details updated successfully!'
            )

            return redirect('internships')

    else:

        form = InternshipForm(instance=internship)

    return render(request, 'edit_internship.html', {
        'form': form,
        'internship': internship
    })


# ---------------- DELETE INTERNSHIP - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_internship(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    internship = get_object_or_404(Internship, id=id)

    internship.delete()

    messages.success(
        request,
        'Internship deleted successfully!'
    )

    return redirect('internships')


# ---------------- EDIT SKILL - ADMIN ONLY ----------------

@login_required
def edit_skill(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    skill = get_object_or_404(Skill, id=id)

    if request.method == 'POST':

        skill_name = request.POST.get('name', '').strip()

        if not skill_name:

            messages.error(
                request,
                'Please enter a skill name.'
            )

        elif Skill.objects.filter(
            name__iexact=skill_name
        ).exclude(id=skill.id).exists():

            messages.error(
                request,
                'This skill already exists.'
            )

        else:

            skill.name = skill_name
            skill.save()

            messages.success(
                request,
                'Skill updated successfully!'
            )

            return redirect('internships')

    return render(request, 'edit_skill.html', {
        'skill': skill
    })


# ---------------- DELETE SKILL - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_skill(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    skill = get_object_or_404(Skill, id=id)

    skill.delete()

    messages.success(
        request,
        'Skill deleted successfully!'
    )

    return redirect('internships')


# ---------------- EDIT APPLICATION SKILL - ADMIN ONLY ----------------

@login_required
def edit_application_skill(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    item = get_object_or_404(ApplicationSkill, id=id)

    if request.method == 'POST':

        application_id = request.POST.get('application')
        skill_id = request.POST.get('skill')

        application = get_object_or_404(
            Application,
            id=application_id
        )

        skill = get_object_or_404(
            Skill,
            id=skill_id
        )

        duplicate = ApplicationSkill.objects.filter(
            application=application,
            skill=skill
        ).exclude(id=item.id).exists()

        if duplicate:

            messages.error(
                request,
                'This skill is already linked to this application.'
            )

        else:

            item.application = application
            item.skill = skill
            item.save()

            messages.success(
                request,
                'Application skill updated successfully!'
            )

            return redirect('internships')

    return render(request, 'edit_application_skill.html', {
        'item': item,
        'applications': Application.objects.all(),
        'skills': Skill.objects.all()
    })


# ---------------- DELETE APPLICATION SKILL - ADMIN ONLY ----------------

@login_required
@require_POST
def delete_application_skill(request, id):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    item = get_object_or_404(ApplicationSkill, id=id)

    item.delete()

    messages.success(
        request,
        'Application skill deleted successfully!'
    )

    return redirect('internships')


# ---------------- SIGNUP ----------------

def signup(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        college = request.POST.get('college', '').strip()
        course = request.POST.get('course', '').strip()

        if not all([
            username,
            email,
            password,
            confirm_password,
            name,
            phone,
            college,
            course
        ]):

            messages.error(
                request,
                'Please fill in all required fields.'
            )

            return redirect('signup')

        if password != confirm_password:

            messages.error(
                request,
                'Passwords do not match.'
            )

            return redirect('signup')

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                'Username already exists.'
            )

            return redirect('signup')

        if User.objects.filter(email=email).exists():

            messages.error(
                request,
                'Email already exists.'
            )

            return redirect('signup')

        with transaction.atomic():

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            user_group, created = Group.objects.get_or_create(
                name='User'
            )

            user.groups.add(user_group)

            Users.objects.create(
                user=user,
                name=name,
                email=email,
                phone=phone,
                college=college,
                course=course
            )

        messages.success(
            request,
            'Account and user profile created successfully!'
        )

        return redirect('login')

    return render(request, 'signup.html')


# ---------------- LOGIN ----------------

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_superuser or user.groups.filter(
                name='Admin'
            ).exists():

                dashboard = 'admin_dashboard'

            elif user.groups.filter(name='User').exists():

                dashboard = 'user_dashboard'

            else:

                messages.error(
                    request,
                    'You do not have an assigned role.'
                )

                return redirect('login')

            login(request, user)

            return redirect(dashboard)

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'login.html')


# ---------------- LOGOUT ----------------

@login_required
@require_POST
def user_logout(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('login')


# ---------------- ADMIN DASHBOARD ----------------

@login_required
def admin_dashboard(request):

    if check_role(request, 'Admin'):

        applications = Application.objects.select_related(
            'user'
        ).all()

        users = User.objects.all()

        return render(request, 'admin_dashboard.html', {
            'applications': applications,
            'users': users,
        })

    return render(request, 'access_denied.html', status=403)


# ---------------- USER DASHBOARD ----------------

@login_required
def user_dashboard(request):

    if not check_role(request, 'User'):
        return render(request, 'access_denied.html', status=403)

    student_profile = Users.objects.filter(
        user=request.user
    ).first()

    if student_profile is None:

        messages.error(
            request,
            'Your user profile could not be found.'
        )

        return redirect('home')

    if request.method == 'POST':

        old_image_name = (
            student_profile.profile_image.name
            if student_profile.profile_image
            else None
        )

        form = StudentProfileForm(
            request.POST,
            request.FILES,
            instance=student_profile
        )

        if form.is_valid():

            updated_profile = form.save()

            new_image_name = (
                updated_profile.profile_image.name
                if updated_profile.profile_image
                else None
            )

            if (
                old_image_name
                and old_image_name != new_image_name
            ):

                default_storage.delete(old_image_name)

            messages.success(
                request,
                'Profile picture updated successfully!'
            )

            return redirect('user_dashboard')

        messages.error(
            request,
            'Please select a valid image.'
        )

    else:

        form = StudentProfileForm(
            instance=student_profile
        )

    applications = Application.objects.filter(
        user=request.user
    )

    return render(request, 'user_dashboard.html', {
        'applications': applications,
        'user': request.user,
        'student_profile': student_profile,
        'profile_form': form,
    })


# ---------------- ADD COMPANY - ADMIN ONLY ----------------

@login_required
def add_company(request):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    if request.method == 'POST':

        form = CompanyForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Company added successfully!'
            )

            return redirect('internships')

        messages.error(
            request,
            'Please correct the errors below.'
        )

    else:

        form = CompanyForm()

    return render(request, 'add_company.html', {
        'form': form
    })


# ---------------- ADD INTERNSHIP - ADMIN ONLY ----------------

@login_required
def add_internship(request):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    if request.method == 'POST':

        form = InternshipForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Internship added successfully!'
            )

            return redirect('internships')

        messages.error(
            request,
            'Please correct the errors below.'
        )

    else:

        form = InternshipForm()

    return render(request, 'add_internship.html', {
        'form': form
    })


# ---------------- ADD SKILL - ADMIN ONLY ----------------

@login_required
def add_skill(request):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    if request.method == 'POST':

        skill_name = request.POST.get('name', '').strip()

        if not skill_name:

            messages.error(
                request,
                'Please enter a skill name.'
            )

        elif Skill.objects.filter(
            name__iexact=skill_name
        ).exists():

            messages.error(
                request,
                'This skill already exists.'
            )

        else:

            Skill.objects.create(name=skill_name)

            messages.success(
                request,
                'Skill added successfully!'
            )

            return redirect('internships')

    return render(request, 'add_skill.html')


# ---------------- ADD APPLICATION SKILL - ADMIN ONLY ----------------

@login_required
def add_application_skill(request):

    if not check_role(request, 'Admin'):
        return render(request, 'access_denied.html', status=403)

    if request.method == 'POST':

        application_id = request.POST.get('application')
        skill_id = request.POST.get('skill')

        application = get_object_or_404(
            Application,
            id=application_id
        )

        skill = get_object_or_404(
            Skill,
            id=skill_id
        )

        if ApplicationSkill.objects.filter(
            application=application,
            skill=skill
        ).exists():

            messages.error(
                request,
                'This skill is already linked to this application.'
            )

        else:

            ApplicationSkill.objects.create(
                application=application,
                skill=skill
            )

            messages.success(
                request,
                'Application skill added successfully!'
            )

            return redirect('internships')

    return render(request, 'add_application_skill.html', {
        'applications': Application.objects.all(),
        'skills': Skill.objects.all()
    })


# ---------------- AJAX INTERNSHIP SEARCH ----------------

@login_required
def internship_search(request):

    query = request.GET.get('q', '').strip()

    internships = Internship.objects.filter(
        Q(title__icontains=query) |
        Q(company__name__icontains=query) |
        Q(location__icontains=query) |
        Q(mode__icontains=query)
    )

    internship_ids = list(
        internships.values_list('id', flat=True)
    )

    return JsonResponse({
        'ids': internship_ids
    })
