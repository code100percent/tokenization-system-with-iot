from django.test import TestCase
from .models import TokenService_info

class TokenServiceInfoModelTest(TestCase):

    def setUp(self):
        TokenService_info.objects.create(
            form_link="http://example.com/form",
            next_token_number=1,
            max_tokens=10,
            next_turn_id=2,
            next_turn_name="Turn 1"
        )

    def test_token_service_info_creation(self):
        token_service_info = TokenService_info.objects.get(form_link="http://example.com/form")
        self.assertEqual(token_service_info.next_token_number, 1)
        self.assertEqual(token_service_info.max_tokens, 10)
        self.assertEqual(token_service_info.next_turn_id, 2)
        self.assertEqual(token_service_info.next_turn_name, "Turn 1")

    def test_form_link(self):
        token_service_info = TokenService_info.objects.get(form_link="http://example.com/form")
        self.assertTrue(token_service_info.form_link.startswith("http://"))