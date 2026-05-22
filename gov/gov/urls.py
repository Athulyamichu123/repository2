"""
URL configuration for gov project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from main import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
   path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),

    path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
    path('gov_dashboard/', views.gov_dashboard, name='gov_dashboard'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('profile/', views.profile, name='profile'),
    path('view-profile/', views.view_profile, name='view_profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('schemes/', views.view_schemes, name='schemes'),
    path('recommended/', views.recommended_schemes, name='recommended'),
#     path('apply/<int:id>/', views.apply_scheme, name='apply'),
#     path('my_applications/', views.my_applications, name='my_applications'),
#     path('gov_applications/', views.gov_applications, name='gov_applications'),
# path('approve/<int:id>/', views.approve_application, name='approve'),
# path('reject/<int:id>/', views.reject_application, name='reject'),
path('add_complaint/', views.add_complaint, name='add_complaint'),
path('my_complaints/', views.my_complaints, name='my_complaints'),

path('admin_complaints/', views.admin_complaints, name='admin_complaints'),
path('reply/<int:id>/', views.reply_complaint, name='reply'),
path('add_scheme/', views.add_scheme, name='add_scheme'),
# path('apply-scheme/<int:id>/', views.apply_scheme, name='apply_scheme'),

path('edit_scheme/<int:id>/', views.edit_scheme, name='edit_scheme'),
path('delete_scheme/<int:id>/', views.delete_scheme, name='delete_scheme'),
path('view_schemes/', views.view_schemes, name='view_schemes'),

# path('gov_reports/', views.gov_reports, name='gov_reports'),
# path('scheme_report/', views.scheme_report, name='scheme_report'),
path('about/', views.about, name='about'),
path('admin-users/', views.admin_users, name='admin_users'),
path('deactivate_user/<int:id>/',
     views.deactivate_user,
     name='deactivate_user'),

path('activate_user/<int:id>/',
     views.activate_user,
     name='activate_user'),

path('delete_user/<int:id>/',
     views.delete_user,
     name='delete_user'),
path( 'admin-view-schemes/', views.admin_view_schemes,name='admin_view_schemes'),
path('apply-scheme/<int:id>/', views.apply_scheme, name='apply_scheme'),

    # Step 2: upload income certificate + final submit
path('upload-certificate/<int:id>/', views.upload_certificate, name='upload_certificate'),
 path('my-applications/', views.my_applications, name='my_applications'),

    # Government views
    path('gov-applications/', views.gov_applications, name='gov_applications'),

    path('approve/<int:id>/', views.approve_application, name='approve_application'),
    path('reject/<int:id>/', views.reject_application, name='reject_application'),

    # Reports
    path('gov-reports/', views.gov_reports, name='gov_reports'),
    path('scheme-report/', views.scheme_report, name='scheme_report'),
   
]
# MEDIA FILES
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )