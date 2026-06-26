{
    'name': 'Truck Turnaround Time (TAT Tracker)',
    'version': '18.0.1.0.0',
    'summary': 'Track, manage, and optimize truck turnaround times in your yard.',
    'description': """
        A specialized module for Yard Management.
        Track check-in, check-out, and calculate turnaround times for trucks.
    """,
    'category': 'Inventory/Delivery',
    'author': 'hongngocphu2005',
    'website': 'https://github.com/hongngocphu2005-beep/Truck-Turnaround-Time-Tracker',
    'license': 'LGPL-3',
    'depends': ['base', 'fleet'],
    'data': [
        'security/ir.model.access.csv',
        'views/tat_record_views.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
}