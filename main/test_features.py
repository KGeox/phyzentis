from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils.html import escape

from .models import Assignment, Submission
from .simulation_catalog import NEW_SIMULATIONS


class SimulationFeatureTests(TestCase):
    def test_all_new_simulations_render(self):
        self.assertEqual(len(NEW_SIMULATIONS), 20)
        for sim in NEW_SIMULATIONS:
            with self.subTest(slug=sim['slug']):
                response = self.client.get(reverse('new_simulation', args=[sim['slug']]))
                self.assertContains(response, escape(sim['name']))
                self.assertContains(response, 'sim-config')

    def test_library_links_all_simulations(self):
        response = self.client.get(reverse('simulations'))
        for sim in NEW_SIMULATIONS:
            self.assertContains(response, reverse('new_simulation', args=[sim['slug']]))

    def test_unknown_simulation_returns_404(self):
        self.assertEqual(self.client.get(reverse('new_simulation', args=['unknown'])).status_code, 404)

    def test_teacher_can_grade_submission(self):
        users = get_user_model().objects
        teacher = users.create_user(username='teacher', is_staff=True)
        student = users.create_user(username='student')
        assignment = Assignment.objects.create(
            teacher=teacher, title='Projectile lab', simulation='Projectile Motion',
            instructions='Measure range.',
        )
        submission = Submission.objects.create(assignment=assignment, student=student)
        self.client.force_login(teacher)
        response = self.client.post(reverse('grade_submission', args=[submission.pk]), {'score': '85.5'})
        self.assertRedirects(response, reverse('teacher_dashboard'))
        submission.refresh_from_db()
        self.assertEqual(submission.score, 85.5)

    def test_student_sees_assignments(self):
        users = get_user_model().objects
        teacher = users.create_user(username='teacher', is_staff=True)
        student = users.create_user(username='student')
        Assignment.objects.create(teacher=teacher, title='Wave lab', simulation='Progressive Waves',
                                  instructions='Measure wavelength.')
        self.client.force_login(student)
        self.assertContains(self.client.get(reverse('lab_dashboard')), 'Wave lab')

    def test_worker_is_served_as_javascript(self):
        response = self.client.get(reverse('service_worker'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('javascript', response['Content-Type'])
