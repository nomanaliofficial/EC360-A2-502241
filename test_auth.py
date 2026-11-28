import unittest
from auth_service import register_user, USERS_DB

class TestAuthService(unittest.TestCase):
    def setUp(self):
        USERS_DB.clear()

    def test_successful_registration(self):
        res = register_user("alice@example.com", "StrongPass123!")
        self.assertEqual(res["status"], 201)
        self.assertEqual(res["data"]["status"], "pending_verification")

    def test_duplicate_registration_conflict(self):
        register_user("alice@example.com", "StrongPass123!")
        res = register_user("alice@example.com", "StrongPass123!")
        self.assertEqual(res["status"], 409)

if __name__ == "__main__":
    unittest.main()
