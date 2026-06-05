import os
import sys
import gettext
import django

# Monkeypatch gettext.translation
_original_translation = gettext.translation
def _patched_translation(*args, **kwargs):
    kwargs.pop('codeset', None)
    return _original_translation(*args, **kwargs)
gettext.translation = _patched_translation

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'server.settings')
django.setup()

from database import models
from database import utils

email = "Ikan44@gmail.com"
privilege = "S"

user_qs = models.UserMetaData.objects.filter(email=email)
if user_qs.exists():
    user = user_qs.first()
    utils.check_primary(user)
    r = utils.update_user_rep(user, type=privilege)
    print("SUCCESS: User updated with status", r)
else:
    print("ERROR: User not found in database.")
