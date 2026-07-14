from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    @api.constrains('date_order')
    def _check_date_order_permission(self):
        """Check if user has permission to edit date_order"""
        for record in self:
            if record.id:
                original = self.env['sale.order'].browse(record.id)
                if original and original.date_order != record.date_order:
                    if not self.env.user.has_group('edit_order_date.group_edit_order_date'):
                        raise ValidationError(_(
                            "You don't have permission to edit the Order Date.\n"
                            "Please contact your administrator."
                        ))

    def write(self, vals):
        """Check permission before updating"""
        if 'date_order' in vals:
            for record in self:
                if record.date_order and vals['date_order'] != record.date_order:
                    if not self.env.user.has_group('edit_order_date.group_edit_order_date'):
                        raise ValidationError(_(
                            "You don't have permission to edit the Order Date for: %s"
                            % record.name
                        ))
        return super(SaleOrder, self).write(vals)