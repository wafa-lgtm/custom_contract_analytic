# Odoo 18 Contract Analytic Distribution Overrider

## Overview
This custom Odoo 18 module enhances the OCA `contract` application by ensuring seamless financial tracking across recurring contracts. It overrides the `_prepare_invoice_line` method to automatically inject the parent contract's analytic account into generated invoice lines.

## Technical Mechanics
In Odoo 18, analytic accounting utilizes a JSON dictionary format (`analytic_distribution`). This module ensures that when recurring invoices are generated:
* It fetches the `analytic_account_id` from the parent `contract.contract`.
* It safely merges this into the existing `analytic_distribution` dictionary of the `contract.line` using a 100% allocation (`{str(analytic_account_id): 100}`).
* **Safe Inheritance:** It preserves any existing line-level analytic rules or manual entries, injecting the contract-level account over the top without breaking core logic.

## Dependencies
* `contract`
* `analytic`
* `base`
* `contacts`

## Business Value
Allows enterprises to perfectly track the profitability of long-term recurring contracts by ensuring every automated invoice line is strictly tied to the correct analytic account, eliminating manual data entry during the billing cycle.
