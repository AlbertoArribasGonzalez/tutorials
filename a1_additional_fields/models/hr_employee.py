from odoo import fields, models


class HrEmployee(models.Model):
    """Añade a la ficha del empleado los datos de RRHH que no existen en Odoo."""

    _inherit = 'hr.employee'

    # Son datos personales: el grupo impide que los vea quien no es de RRHH
    a1_first_name = fields.Char(string='First name', groups='hr.group_hr_user')
    a1_first_surname = fields.Char(string='First surname', groups='hr.group_hr_user')
    a1_second_surname = fields.Char(string='Second surname', groups='hr.group_hr_user')
    a1_document_type = fields.Selection(
        selection=[
            ('dni', 'DNI'),
            ('nie', 'NIE'),
            ('passport', 'Passport'),
            ('other', 'Other'),
        ],
        string='Document type',
        groups='hr.group_hr_user',
    )
    a1_document_number = fields.Char(string='Document number', groups='hr.group_hr_user')
    a1_company_type = fields.Selection(
        selection=[
            ('tga', 'TGA'),
            ('aws', 'AWS'),
            ('alo', 'ALO'),
            ('aw_brasil', 'AW Brasil'),
            ('wind_mexico', 'Wind Mexico'),
        ],
        string='Company type',
        groups='hr.group_hr_user',
    )
    a1_active_contracts = fields.Integer(string='Active contracts', groups='hr.group_hr_user')
    a1_management_center = fields.Char(string='Management center', groups='hr.group_hr_user')
    a1_division = fields.Char(string='Division', groups='hr.group_hr_user')
    a1_area = fields.Char(string='Area', groups='hr.group_hr_user')
    a1_status = fields.Selection(
        selection=[
            ('active', 'Active'),
            ('inactive', 'Inactive'),
        ],
        string='Employee status',
        groups='hr.group_hr_user',
    )
    a1_managers = fields.Char(string='Managers', groups='hr.group_hr_user')
    a1_short_number = fields.Char(string='Short number', groups='hr.group_hr_user')
    a1_desk_phone = fields.Char(string='Desk phone', groups='hr.group_hr_user')
