# © 2026 Custom Development
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Custom Contract Analytics",
    "version": "18.0.1.0.0",
    "category": "Contract Management",
    "summary": "Analytics integration for OCA contract module",
    "license": "AGPL-3",
    "author": "Custom Development",
    "depends": [
        "base",
        "contacts",
        "contract",
        "analytic",
    ],
    "data": [
        "views/contract_view.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
