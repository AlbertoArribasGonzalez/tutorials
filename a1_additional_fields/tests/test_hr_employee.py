from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestHrEmployee(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.employee = cls.env['hr.employee'].create({
            'name': 'Ana García López',
            'a1_first_surname': 'García',
            'a1_second_surname': 'López',
            'a1_document_type': 'dni',
        })

    def test_hr_user_can_read_fields(self):
        user = new_test_user(self.env, login='a1_hr', groups='hr.group_hr_user')
        employee = self.employee.with_user(user)
        self.assertEqual(employee.a1_first_surname, 'García')
        self.assertEqual(employee.a1_second_surname, 'López')
        self.assertEqual(employee.a1_document_type, 'dni')

    def test_internal_user_cannot_read_fields(self):
        user = new_test_user(self.env, login='a1_internal', groups='base.group_user')
        with self.assertRaises(AccessError):
            self.employee.with_user(user).read(['a1_first_surname'])
