from django.test import TestCase


class UserEndpointsTest(TestCase):
    def test_login(self):
        response = self.client.get("/Users/login/")
        self.assertEqual(response.status_code, 200)

    def test_register(self):
        response = self.client.get("/Users/register/")
        self.assertEqual(response.status_code, 200)

    def test_fargot_password(self):
        response = self.client.get("/Users/fargot-password/")
        self.assertEqual(response.status_code, 200)
