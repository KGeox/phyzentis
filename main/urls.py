from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sim/<slug:slug>/', views.new_simulation, name='new_simulation'),
    path('service-worker.js', views.service_worker, name='service_worker'),
    path('teacher/submission/<int:submission_id>/grade/', views.grade_submission, name='grade_submission'),
    path('simulations/', views.simulations, name='simulations'),
    path('pendulum/', views.pendulum, name='pendulum'),
    path('string/', views.string_pend, name='string'),
    path('double_slit/', views.double_slit, name='double_slit'),
    path('circular_motion/', views.circular_motion, name='circular_motion'),
    path('h_circular_motion/', views.h_circular_motion, name='h_circular_motion'),
    path('banked_track/', views.banked_track, name='banked_track'),
    path('photoelectric/', views.photoelectric, name='photoelectric'),
    path('atoms/', views.atoms, name='atoms'),
    path('weightlessness/', views.weightlessness, name='weightlessness'),
    path('heat_conduction/', views.heat_conduction, name='heat_conduction'),
    path('lab/', views.lab_dashboard, name='lab_dashboard'),
    path('lab/save/', views.save_experiment, name='save_experiment'),
    path('lab/report/<int:pk>/', views.report, name='report'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('assignment/<int:assignment_id>/', views.assignment_detail, name='assignment_detail'),
    path('teacher/assignment/<int:assignment_id>/submit/', views.submit_assignment, name='submit_assignment'),
]
