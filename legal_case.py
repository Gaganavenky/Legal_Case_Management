from odoo import api, fields, models


class LegalCase(models.Model):
    _name = "legal.case"
    _description = "Legal Case"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Case Reference", required=True, copy=False, default=lambda self: "New")
    client_id = fields.Many2one("res.partner", string="Client", required=True)
    responsible_lawyer_id = fields.Many2one("res.partner", string="Responsible Lawyer", required=True)
    stage = fields.Selection(
        [("intake", "Intake"), ("active", "Active"), ("closed", "Closed")],
        default="intake",
        tracking=True,
    )
    open_date = fields.Date(string="Open Date", default=fields.Date.context_today)
    close_date = fields.Date(string="Close Date")
    fixed_fee_amount = fields.Monetary(string="Fixed Fee")
    currency_id = fields.Many2one("res.currency", string="Currency", default=lambda self: self.env.company.currency_id.id)
    hearing_ids = fields.One2many("legal.hearing", "case_id", string="Hearings")
    hearing_count = fields.Integer(string="Hearings", compute="_compute_hearing_count")

    @api.model
    def create(self, vals):
        if vals.get("name", "New") in (False, "", "New"):
            vals["name"] = self.env["ir.sequence"].next_by_code("legal.case") or "/"
        rec = super().create(vals)
        rec.message_post(body=f"Case {rec.name} created.")
        return rec

    def write(self, vals):
        res = super().write(vals)
        for rec in self:
            if "stage" in vals:
                rec.message_post(body=f"Case {rec.name} moved to {rec.stage}.")
        return res

    def _compute_hearing_count(self):
        for rec in self:
            rec.hearing_count = len(rec.hearing_ids)

    def action_close_case(self):
        for rec in self:
            rec.stage = "closed"
            rec.close_date = fields.Date.context_today(self)

    def action_create_invoice(self):
        AccountMove = self.env.get("account.move")
        if not AccountMove:
            return False
        for rec in self:
            if not rec.fixed_fee_amount:
                continue
            move = AccountMove.create(
                {
                    "move_type": "out_invoice",
                    "partner_id": rec.client_id.id,
                    "invoice_line_ids": [
                        (0, 0, {"name": f"Fixed fee for case {rec.name}", "quantity": 1.0, "price_unit": rec.fixed_fee_amount})
                    ],
                }
            )
            rec.message_post(body=f"Invoice {move.name or ''} created for case.")
        return True