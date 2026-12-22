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
Companies with recurring contracts can follow revenue per contract without filling in the analytic account by hand on each invoice.

## Installation

1. Install the OCA `contract` module for Odoo 18 ([OCA/contract](https://github.com/OCA/contract)).
2. Copy this folder into your addons path as `custom_contract_analytic`.
3. Update the apps list and install **Custom Contract Analytics**.
4. Open a contract, choose its **Analytic Account**, and create an invoice from it.

## Structure

| File | Role |
|---|---|
| `models/contract.py` | Adds the analytic account field to the contract |
| `models/contract_line.py` | Adds that account to each prepared invoice line |
| `views/contract_view.xml` | Shows the field on the contract form |

## Testing and known limitations

- There are no automated tests yet.
- The contract's account is always added at 100%. If a line already has its own distribution, the total can go above 100%, so check those lines.
- It is written for Odoo 18 only.

## License

AGPL-3.0 or later, as declared in the module manifest.
