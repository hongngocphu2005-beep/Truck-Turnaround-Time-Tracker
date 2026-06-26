from odoo import models, fields, api

class TATRecord(models.Model):
    _name = 'tat.record'
    _description = 'Truck Turnaround Time Record'

    name = fields.Char(string='Reference', required=True, copy=False, default='New')
    truck_plate = fields.Char(string='Truck License Plate', required=True)
    check_in = fields.Datetime(string='Check-In Time', required=True, default=fields.Datetime.now)
    check_out = fields.Datetime(string='Check-Out Time')
    turnaround_time = fields.Float(string='TAT (Hours)', compute='_compute_tat', store=True)

    @api.depends('check_in', 'check_out')
    def _compute_tat(self):
        for record in self:
            if record.check_in and record.check_out:
                diff = record.check_out - record.check_in
                record.turnaround_time = diff.total_seconds() / 3600
            else:
                record.turnaround_time = 0.0