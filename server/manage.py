#!/usr/bin/env python
import os
import sys
import gettext

# Monkeypatch gettext.translation to handle Python 3.11+ where the 'codeset' argument was removed
_original_translation = gettext.translation
def _patched_translation(*args, **kwargs):
    kwargs.pop('codeset', None)
    return _original_translation(*args, **kwargs)
gettext.translation = _patched_translation

import django.utils.six
import importlib.util

# Patch django's bundled six and standalone six to be PEP 451 / Python 3.13 compatible
def _patched_find_spec(self, fullname, path, target=None):
    loader = self.find_module(fullname, path)
    if loader is not None:
        return importlib.util.spec_from_loader(fullname, loader)
    return None

django.utils.six._SixMetaPathImporter.find_spec = _patched_find_spec
try:
    import six
    six._SixMetaPathImporter.find_spec = _patched_find_spec
except ImportError:
    pass


if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'server.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
