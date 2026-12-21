from odoo import Command, models


class EstateProperty(models.Model):
    _inherit = "estate.property"

    def action_sold(self):
        # 1. Comprobar que el usuario puede modificar ESTAS propiedades
        self.check_access("write")

        # 2. Ejecutar el "Sold" original (cambia el estado, comprueba que no esté cancelada…)
        res = super().action_sold()

        # 3. Crear la factura saltándose los permisos de facturación
        for prop in self:
            self.env["account.move"].sudo().create(
                {
                    "partner_id": prop.buyer_id.id,
                    "move_type": "out_invoice",
                    "invoice_line_ids": [
                        Command.create(
                            {
                                "name": "6% of the selling price",
                                "quantity": 1,
                                "price_unit": prop.selling_price * 0.06,
                            }
                        ),
                        Command.create(
                            {
                                "name": "Administrative fees",
                                "quantity": 1,
                                "price_unit": 100.0,
                            }
                        ),
                    ],
                }
            )
        return res