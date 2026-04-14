from django.test import TestCase #Django testing class
from .views import HomePageView
from django.urls import reverse #helps generate URLS
from .models import News #your database model


# Create your tests here.
#Simpla test when there is no models

class NewsModelTest(TestCase):
    def setUp(self):
        News.objects.create(title = 'Mavzu', text='yangilik matni')
        # we are settupping the datbases models
        # Bu haqiyqiy baza bilan emas , python vaqtinchalik malumotlar bazasini yaratib manabu postni qoshadi
        # hozir bu yerda bitta obyekt yaratdik

    def test_text_content(self):
        news = News.objects.get(id = 1) # tepada yaratgan bitta dona objectni chaqirvotti id si 1 ga teng
        expected_object_title = f'{news.title}'
        expected_object_text = f'{news.text}'
        self.assertEqual(expected_object_title, 'Mavzu')
        self.assertEqual(expected_object_text, 'yangilik matni')


class HomePageViewTest(TestCase):
    def setUp(self):
        News.objects.create(title='Mavzu', text='yangilik matni')

    def test_view_urls_excists_at_proper_url(self):
        resp = self.client.get('/')
        self.assertEqual(resp.status_code, 200)

    def test_view_url_by_name(self):
        resp = self.client.get(reverse('home'))
        self.assertEqual(resp.status_code, 200)

    def test_view_uses_correct_template(self):
        resp = self.client.get(reverse('home'))
        self.assertEqual(resp.status_code,'home.html')
        self.assertTemplateUsed(resp, 'home.html')