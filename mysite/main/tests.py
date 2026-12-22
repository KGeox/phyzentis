from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import SavedExperiment


class PhySimSmokeTests(TestCase):
    def test_home_and_simulation_library_load(self):
        self.assertEqual(self.client.get(reverse('home')).status_code, 200)
        self.assertEqual(self.client.get(reverse('simulations')).status_code, 200)

    def test_new_simulations_load(self):
        for name in ['banked_track', 'photoelectric', 'atoms', 'weightlessness', 'heat_conduction']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_save_requires_login(self):
        response = self.client.post(reverse('save_experiment'), data='{}', content_type='application/json')
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_save(self):
        user = get_user_model().objects.create_user(username='student', password='strong-pass-123')
        self.client.force_login(user)
        response = self.client.post(reverse('save_experiment'), data='{"simulation":"Pendulum","title":"Trial"}', content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(SavedExperiment.objects.count(), 1)
