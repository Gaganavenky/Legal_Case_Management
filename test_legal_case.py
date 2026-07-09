from odoo.tests.common import TransactionCase
from odoo.fields import DateTime

class TestLegalCase(TransactionCase):
    def setUp(self):
        super().setUp()
        self.partner_client = self.env['res.partner'].create({'name':'TC Client'})
        self.partner_lawyer = self.env['res.partner'].create({'name':'TC Lawyer'})

    def test_case_create_and_hearing(self):
        case = self.env['legal.case'].create({
            'client_id': self.partner_client.id,
            'responsible_lawyer_id': self.partner_lawyer.id,
        })
        self.assertTrue(case.id)
        hearing = self.env['legal.hearing'].create({
            'name': 'Initial hearing',
            'case_id': case.id,
            'date_start': DateTime.now(),
        })
        self.assertEqual(hearing.case_id.id, case.id)