# © 2026 Custom Development
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class ContractLine(models.Model):
    _inherit = "contract.line"

    def _prepare_invoice_line(self):
        """Inject the contract-level analytic account into invoice lines.

        When an analytic_account_id is set on the parent contract, this
        override merges it into the ``analytic_distribution`` dictionary
        that Odoo 18 uses on ``account.move.line``.  The format expected
        by Odoo is ``{str(analytic_account_id): 100}`` (100 = 100 %).

        If the contract line already carries its own analytic distribution
        (set manually or computed by analytic rules), the contract-level
        account is merged on top — existing entries are preserved and only
        the contract-level account is added/overwritten.
        """
        res = super()._prepare_invoice_line()
        analytic_account = self.contract_id.analytic_account_id
        if analytic_account:
            current_distribution = res.get("analytic_distribution") or {}
            # Merge: existing line-level distributions are kept;
            # the contract-level account is added with 100 % allocation.
            current_distribution[str(analytic_account.id)] = 100
            res["analytic_distribution"] = current_distribution
        return res
