from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class UsernameOrEmailBackend(ModelBackend):
    """Authenticate with either the username or the e-mail address."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get("email") or kwargs.get("username")
        if username is None or password is None:
            return None

        UserModel = get_user_model()
        identifier = username.strip()
        try:
            if "@" in identifier:
                user = UserModel.objects.get(email__iexact=identifier)
            else:
                user = UserModel.objects.get(username__iexact=identifier)
        except UserModel.DoesNotExist:
            # Keep the timing close to the password-check path.
            UserModel().set_password(password)
            return None
        except UserModel.MultipleObjectsReturned:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
