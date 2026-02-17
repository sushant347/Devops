from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

class ProductIntegrationTestCase(TestCase):
    def test_create_product(self):
        response =self.client.post(
            reverse("home"),
            {"name":"cheap product", "price": 50}
        )
        self.assertEqual(response.status_code, 302)
        
        #cheap product should not exit due to save() Logic 
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name="cheap product")
            
            