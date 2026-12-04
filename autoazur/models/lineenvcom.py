# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Lineenvcom(models.Model):
    _name = 'x_lineenvcom'
    _description = 'x_lineenvcom'
    
    x_name = fields.Char(string="Descripción",store=True,default="lineenvcom")
    x_studio_orden_de_venta = fields.Many2one('sale.order',string="Orden de Venta",store=True)
    x_studio_producto = fields.Many2one('product.product',string="Producto",store=True)
    x_studio_cantidad = fields.Float(string="Cantidad",store=True)
    x_studio_precio_unitario = fields.Float(string="Precio Unitario",store=True)
    x_studio_subtotal = fields.Float(string="Subtotal",store=True,compute='_compute_subtotal')
    x_studio_company_id = fields.Many2one('res.company',string="Empresa",store=True)

    @api.depends('x_studio_cantidad','x_studio_precio_unitario','x_studio_producto')
    def _compute_subtotal(self):
        for record in self:
            if record.x_studio_cantidad:
                record.x_studio_subtotal = record.x_studio_cantidad * record.x_studio_precio_unitario

class Facturasaz(models.Model):
    _name = 'x_facturas_az'
    _description = 'x_facturas_az'

    x_name = fields.Char(string="Folio", store=True)
    x_studio_orden_de_venta = fields.Many2one('sale.order', string="Orden de Venta", store=True)
    x_studio_documento = fields.Selection([
        ('factura', 'factura'),
        ('nota_credito', 'nota_credito'),],
        string="Documento", default=False, store=True)
    x_studio_origen = fields.Selection([
        ('AZ', 'AZ'),
        ('MP', 'MP'), ],
        string="Origen", default=False, store=True)
    x_studio_tipo = fields.Selection([
        ('pdf', 'pdf'),
        ('xml', 'xml'), ],
        string="Tipo", default=False, store=True)
    x_studio_status = fields.Char(string="Status", store=True)
    x_studio_archivo_filename = fields.Char(string='Nombre del Archivo')
    x_studio_archivo = fields.Binary(string="Archivo", filename='x_studio_archivo_filename', store=True)
