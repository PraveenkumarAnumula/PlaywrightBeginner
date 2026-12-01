"""Test settings. Override any of these with environment variables.

PowerShell example:
    $env:ADMIN_PASSWORD = "something-else"; uv run pytest
"""

import os

# Public demo credentials published on automationintesting.online.
# On a real project, never hard-code passwords - read them from env vars / secrets.
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "password")
