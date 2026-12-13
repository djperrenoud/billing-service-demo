"""Invoice API routes."""

from flask import jsonify

from .app import app
from .models import Invoice


@app.route("/invoice/<invoice_id>")
def show_invoice(invoice_id):
    invoice = Invoice.query.get(invoice_id)
    return jsonify(invoice.as_dict())
