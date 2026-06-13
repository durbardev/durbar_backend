# Durbar Backend

This Django REST Framework project contains three custom applications:

- Landing Page Management (`apps.landing_page`)
- Appointment Management (`apps.appointment`)
- System Settings (`apps.system_setting`)

## API routes

- `GET /api/pages/landing/` for the active hero, trusted brands, and services sections
- `POST /api/appointments/` for public appointment requests
- `GET /api/appointments/manage/` for authenticated staff appointment management
- `GET /api/system-setting/` for public system settings
- `/` for Django admin

Appointment management API routes require a staff session. Django admin users and
model permissions are managed within System Settings.
