from django.contrib.auth.forms import AuthenticationForm
from django.core.cache import cache
from django.core.exceptions import ValidationError
import time
import logging


MAX_ATTEMPTS = 5
LOCKOUT_SECONDS = 60
logger = logging.getLogger(__name__)


class CustomLoginForm(AuthenticationForm):

    def clean(self):
        username = self.cleaned_data.get("username", "").strip().lower()
        cache_key = f"login_attempts_{username}"
        lockout_key = f"login_lockout_{username}"

        self.lockout_seconds_remaining = 0

        locked_until = cache.get(lockout_key)

        if locked_until:
            remaining = max(0, int(locked_until - time.time() + 0.99))

            if remaining > 0:
                self.lockout_seconds_remaining = remaining
                raise ValidationError(
                    f"Too many failed login attempts. "
                    f"Please try again in {remaining} seconds."
                )

        try:
            cleaned_data = super().clean()

        except ValidationError:
            attempts = cache.get(cache_key, 0) + 1
            cache.set(cache_key, attempts, timeout=LOCKOUT_SECONDS)

            # FIXED VERSION:
            # Adds a console warning for each failed login attempt.
            # logger.warning(
            #     "Failed login attempt for username '%s'. Attempt number: %s",
            #     username,
            #     attempts
            # )

            if attempts >= MAX_ATTEMPTS:
                locked_until = time.time() + LOCKOUT_SECONDS
                cache.set(
                    lockout_key,
                    locked_until,
                    timeout=LOCKOUT_SECONDS
                )

                # FIXED VERSION:
                # Adds a console warning when an account is temporarily locked after repeated failed logins.
                # logger.warning(
                #     "Account '%s' temporarily locked after repeated failed logins.",
                #     username
                # )

            raise

        cache.delete(cache_key)
        cache.delete(lockout_key)

        return cleaned_data