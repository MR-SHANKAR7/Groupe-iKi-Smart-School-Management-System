from django.db import IntegrityError, transaction
from django.test import TestCase

from accounts.backends import UsernameOrEmailBackend
from accounts.models import LoginEvent, User
from branches.models import Branch


class UserModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.branch_a = Branch.objects.create(code="TNG", name="Branche A")
        cls.branch_b = Branch.objects.create(code="KEN", name="Branche B")

    def test_create_superuser_assigns_super_admin_role(self):
        user = User.objects.create_superuser(
            "root", "root@example.invalid", "TestPass-12345"
        )
        self.assertEqual(user.role, "SUPER_ADMIN")
        self.assertIsNone(user.branch)

    def test_super_admin_cannot_have_branch(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                User.objects.create_user(
                    "bad-super",
                    email="bad-super@example.invalid",
                    password="TestPass-12345",
                    role="SUPER_ADMIN",
                    branch=self.branch_a,
                )

    def test_non_super_admin_requires_branch(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                User.objects.create_user(
                    "bad-teacher",
                    email="bad-teacher@example.invalid",
                    password="TestPass-12345",
                    role="TEACHER",
                )

    def test_email_is_unique_case_insensitively(self):
        User.objects.create_user(
            "teacher-a",
            email="teacher@example.invalid",
            password="TestPass-12345",
            role="TEACHER",
            branch=self.branch_a,
        )
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                User.objects.create_user(
                    "teacher-b",
                    email="TEACHER@EXAMPLE.INVALID",
                    password="TestPass-12345",
                    role="STUDENT",
                    branch=self.branch_b,
                )


class AuthenticationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.branch = Branch.objects.create(code="TNG", name="Branche A")
        cls.user = User.objects.create_user(
            "formateur1",
            email="teacher@example.invalid",
            password="TestPass-12345",
            role="TEACHER",
            branch=cls.branch,
        )

    def setUp(self):
        self.backend = UsernameOrEmailBackend()

    def test_authenticate_with_username(self):
        self.assertEqual(
            self.backend.authenticate(
                None, username="formateur1", password="TestPass-12345"
            ),
            self.user,
        )

    def test_authenticate_with_email_case_insensitively(self):
        self.assertEqual(
            self.backend.authenticate(
                None, username="TEACHER@EXAMPLE.INVALID", password="TestPass-12345"
            ),
            self.user,
        )

    def test_reject_wrong_password(self):
        self.assertIsNone(
            self.backend.authenticate(
                None, username="formateur1", password="wrong-password"
            )
        )

    def test_login_event_records_attempt_without_password(self):
        event = LoginEvent.objects.create(
            attempted_identifier="formateur1",
            user=self.user,
            branch=self.branch,
            branch_code=self.branch.code,
            branch_name=self.branch.name,
            success=True,
            ip_address="127.0.0.1",
            user_agent="test",
        )
        self.assertTrue(event.success)
        self.assertNotIn("password", [field.name for field in event._meta.fields])
