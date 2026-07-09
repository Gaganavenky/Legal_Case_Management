{
    "name": "Legal Case Management (Full)",
    "version": "18.0.1.0.0",
    "summary": "Manage legal cases, clients, hearings, billing, and documents",
    "description": """
Legal Case Management System
============================
This module provides a complete solution for law firms and legal professionals:
- Manage client records
- Register and track cases
- Schedule hearings using Calendar
- Track invoices and billing
- Manage documents and attachments
- Notifications and chatter using Mail
    """,
    "category": "Services/Legal",
    "license": "AGPL-3",
    "author": "Nitin Appajigol",
    "website": "https://github.com/nitinappajigol/legal-case-management",
    "depends": ["base", "mail", "account", "calendar"],
    "data": [
        # Security
        "security/security.xml",
        "security/ir.model.access.csv",
        
        # Data files
        "data/sequence_data.xml",
        "data/demo.xml",
        
        # Views
        "views/menu.xml",
        "views/legal_case_views.xml",
        "views/legal_hearing_views.xml"
    ],
    "images": ["static/description/icon.png"],
    "installable": True,
    "application": True,
    "auto_install": False,
}