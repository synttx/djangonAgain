from django.test import TestCase
from django.urls import reverse

class CityPortalTests(TestCase):

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/home.html')
        self.assertContains(response, 'Величне Місто Київ')

    def test_news_page(self):
        response = self.client.get(reverse('news'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/news.html')
        self.assertContains(response, 'Новини міста')

    def test_news_invalid_subpath(self):
        response = self.client.get('/news/satisfaction/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/news.html')
        self.assertContains(response, 'Новини міста')
        self.assertContains(response, 'invalid-path-alert')
        self.assertContains(response, '/news/satisfaction')

    def test_management_page(self):
        response = self.client.get(reverse('management'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/management.html')
        self.assertContains(response, 'Керівництво міста')

    def test_management_invalid_subpath(self):
        response = self.client.get('/management/wildhorses/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/management.html')
        self.assertContains(response, 'invalid-path-alert')
        self.assertContains(response, '/management/wildhorses')

    def test_facts_page(self):
        response = self.client.get(reverse('facts'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/facts.html')
        self.assertContains(response, 'Цікаві факти про місто')

    def test_contacts_page(self):
        response = self.client.get(reverse('contacts'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/contacts.html')
        self.assertContains(response, 'Контактні телефони служб')

    def test_history_main_page(self):
        response = self.client.get(reverse('history_main'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/history_main.html')
        self.assertContains(response, 'Історія міста Києва')

    def test_history_people_page(self):
        response = self.client.get(reverse('history_people'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/history_people.html')
        self.assertContains(response, 'Видатні кияни')

    def test_history_photos_page(self):
        response = self.client.get(reverse('history_photos'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/history_photos.html')
        self.assertContains(response, 'Історична фотогалерея')

    def test_history_invalid_subpath(self):
        response = self.client.get('/history/someinvalidpath/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'city_app/history_main.html')
        self.assertContains(response, 'invalid-path-alert')
        self.assertContains(response, '/history/someinvalidpath')

    def test_general_invalid_path(self):
        response = self.client.get('/totally-wrong-root-url/')
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, 'city_app/404.html')
        self.assertContains(response, 'Сторінку не знайдено', status_code=404)
        self.assertContains(response, '/totally-wrong-root-url/', status_code=404)
