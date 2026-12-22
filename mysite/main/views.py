import json
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Assignment, SavedExperiment, Submission

SIMULATIONS = [
    {'number':'01','category':'Mechanics','name':'Simple Pendulum','slug':'pendulum','url':'pendulum','description':'Oscillation, gravity, energy and period.'},
    {'number':'02','category':'Oscillations','name':'Mass-Spring Oscillator','slug':'string','url':'string','description':"Hooke's law, restoring force and energy."},
    {'number':'03','category':'Optics','name':"Young's Double Slit",'slug':'double_slit','url':'double_slit','description':'Interference, wavelength and fringe spacing.'},
    {'number':'04','category':'Mechanics','name':'Vertical Circular Motion','slug':'circular_motion','url':'circular_motion','description':'Tension, gravity and loop completion.'},
    {'number':'05','category':'Dynamics','name':'Horizontal Circular Motion','slug':'h_circular_motion','url':'h_circular_motion','description':'Conical pendulum, speed, angle and tension.'},
    {'number':'06','category':'Mechanics','name':'Motion in a Banked Track','slug':'banked_track','url':'banked_track','description':'Safe speed, normal force and live force vectors.'},
    {'number':'07','category':'Modern Physics','name':'Photoelectric Emission','slug':'photoelectric','url':'photoelectric','description':'Photon energy, threshold frequency and electrons.'},
    {'number':'08','category':'Atomic Physics','name':'Atomic Forces','slug':'atoms','url':'atoms','description':'Attraction, repulsion, equilibrium and bound motion.'},
    {'number':'09','category':'Mechanics','name':'Weightlessness','slug':'weightlessness','url':'weightlessness','description':'Elevator acceleration, free fall and spacecraft.'},
    {'number':'10','category':'Thermal Physics','name':'Heat Conduction in Metals','slug':'heat_conduction','url':'heat_conduction','description':'Temperature diffusion and Fourier heat flow.'},
]


def home(request):
    return render(request, 'main/home.html', {'simulations': SIMULATIONS})


def simulations(request):
    return render(request, 'main/simulations.html', {'simulations': SIMULATIONS})


def _sim(name):
    return lambda request: render(request, f'main/{name}.html', {'simulations': SIMULATIONS})

pendulum = _sim('pendulum')
string_pend = _sim('string_pend')
double_slit = _sim('Double_slit')
circular_motion = _sim('circular_motion')
h_circular_motion = _sim('h_circular_motion')
banked_track = _sim('banked_track')
photoelectric = _sim('photoelectric')
atoms = _sim('atoms')
weightlessness = _sim('weightlessness')
heat_conduction = _sim('heat_conduction')


@login_required
def lab_dashboard(request):
    saved = SavedExperiment.objects.filter(user=request.user)
    assignments = Assignment.objects.all() if request.user.is_staff else Assignment.objects.none()
    return render(request, 'main/lab_dashboard.html', {'saved': saved, 'assignments': assignments})


@login_required
@require_POST
def save_experiment(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (ValueError, UnicodeDecodeError):
        return HttpResponseBadRequest('Invalid JSON')
    title = str(payload.get('title') or 'Untitled experiment')[:160]
    obj = SavedExperiment.objects.create(
        user=request.user,
        simulation=str(payload.get('simulation') or 'Unknown')[:80],
        title=title,
        parameters=payload.get('parameters') or {},
        measurements=payload.get('measurements') or [],
        notes=str(payload.get('notes') or '')[:10000],
    )
    return JsonResponse({'ok': True, 'id': obj.id, 'report_url': f'/lab/report/{obj.id}/'})


@login_required
def report(request, pk):
    experiment = get_object_or_404(SavedExperiment, pk=pk, user=request.user)
    return render(request, 'main/report.html', {'experiment': experiment})


@staff_member_required
def teacher_dashboard(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        simulation = request.POST.get('simulation', '').strip()
        instructions = request.POST.get('instructions', '').strip()
        due_date = request.POST.get('due_date') or None
        if title and simulation and instructions:
            Assignment.objects.create(teacher=request.user, title=title, simulation=simulation, instructions=instructions, due_date=due_date)
            return redirect('teacher_dashboard')
    assignments = Assignment.objects.filter(teacher=request.user)
    recent = Submission.objects.select_related('student', 'assignment')[:25]
    return render(request, 'main/teacher_dashboard.html', {'assignments': assignments, 'recent': recent, 'simulations': SIMULATIONS})


@login_required
def assignment_detail(request, assignment_id):
    assignment = get_object_or_404(Assignment, pk=assignment_id)
    return render(request, 'main/assignment_detail.html', {'assignment': assignment})


@login_required
@require_POST
def submit_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, pk=assignment_id)
    try:
        data = json.loads(request.body.decode('utf-8'))
    except (ValueError, UnicodeDecodeError):
        return HttpResponseBadRequest('Invalid JSON')
    submission, _ = Submission.objects.update_or_create(
        assignment=assignment, student=request.user,
        defaults={'data': data, 'score': data.get('score') if isinstance(data, dict) else None},
    )
    return JsonResponse({'ok': True, 'id': submission.id})
