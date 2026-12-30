# Dashboard Data Model and Security Design

The dashboard is a local demonstration for training, tabletop exercises and controlled demonstrations. It supports a scenario catalogue, synthetic incident register, action tracking and JSON export. It is not a SIEM, SOAR, ticketing platform, evidence vault or production incident service.

Records use browser local storage. This is not a secure vault, is not encrypted by the application and is not shared. Use synthetic exercise data only. Never store real incident details, personal data, credentials, production logs or confidential client information. A professional deployment requires authentication, role-based access, server-side authorisation, encryption, tamper-evident audit, secure evidence storage, backup, retention, privacy review and operational support.

Acceptance requires all 20 categories, search and filters, synthetic incident creation and status updates, action tracking, JSON export without network transfer and an explicit local-only warning.
