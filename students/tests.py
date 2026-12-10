from django.test import TestCase
from .models import Student


class StudentModelTests(TestCase):
    def test_create_student(self):
        student = Student.objects.create(name="Alice Martin", sexe="F")
        self.assertEqual(student.name, "Alice Martin")
        self.assertIsNone(student.date_of_birth)
