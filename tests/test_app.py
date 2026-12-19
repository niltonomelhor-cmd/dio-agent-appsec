import unittest

from app import add_lab_user, authenticate, open_lab


class LoginTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database = open_lab()
        cls.addClassCleanup(cls.database.close)
        add_lab_user(cls.database, "Camila", "senha de teste")
        add_lab_user(cls.database, "Renata D'Ávila", "senha de laboratório")

    def test_accepts_known_user_with_correct_password(self):
        self.assertTrue(authenticate(self.database, "Camila", "senha de teste"))

    def test_accepts_legitimate_apostrophe_in_name(self):
        self.assertTrue(
            authenticate(self.database, "Renata D'Ávila", "senha de laboratório")
        )

    def test_rejects_wrong_password(self):
        self.assertFalse(authenticate(self.database, "Camila", "outra senha"))

    def test_rejects_unknown_user(self):
        self.assertFalse(authenticate(self.database, "João", "senha de teste"))
