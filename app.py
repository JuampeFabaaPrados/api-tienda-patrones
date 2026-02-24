from flask import Flask, request, jsonify, Response
from core.db import DBSingleton
from models.product import Product
from patterns.builder import OrderBuilder
from patterns.observer import default_notifier
from patterns.order_state import state_from_name
from patterns.export_decorator import get_exporter

app = Flask(__name__)
db = DBSingleton.instance()

# ---------- Productos ----------
@app.get("/productos")
def list_products():
    return jsonify([p.to_dict() for p in db.products.values()])

@app.post("/productos")
def create_product():
    data = request.get_json(force=True)
    try:
        p = Product(
            id=data["id"],
            nombre=data["nombre"],
            precio=float(data["precio"]),
            categoria=data["categoria"]
        )
        if p.id in db.products:
            return jsonify({"error": "Ya existe un producto con ese id"}), 409
        db.products[p.id] = p
        return jsonify(p.to_dict()), 201
    except KeyError as e:
        return jsonify({"error": f"Falta campo: {e}"}), 400
    except (TypeError, ValueError) as e:
        return jsonify({"error": str(e)}), 400

# ---------- Pedidos ----------
@app.post("/pedidos")
def create_order():
    data = request.get_json(force=True)
    try:
        order_id = db.next_order_id()
        builder = OrderBuilder(
            db=db,
            order_id=order_id,
            cliente=data["cliente"],
            tipo_cliente=data["tipo_cliente"],
            metodo_pago=data["metodo_pago"],
        )
        order = (builder
                 .add_items(data.get("items", []))
                 .apply_discount()
                 .process_payment()
                 .build())

        # Inyectamos Observer + State
        order._notifier = default_notifier()
        order._state_obj = state_from_name(order.estado)

        db.orders[order.id] = order
        return jsonify(order.to_dict()), 201
    except KeyError as e:
        return jsonify({"error": f"Falta campo: {e}"}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.get("/pedidos")
def list_orders():
    return jsonify([o.to_dict() for o in db.orders.values()])

@app.get("/pedidos/<order_id>")
def get_order(order_id: str):
    o = db.orders.get(order_id)
    if o is None:
        return jsonify({"error": "Pedido no encontrado"}), 404
    return jsonify(o.to_dict())

@app.put("/pedidos/<order_id>/avanzar")
def advance_order(order_id: str):
    o = db.orders.get(order_id)
    if o is None:
        return jsonify({"error": "Pedido no encontrado"}), 404

    o._state_obj = state_from_name(o.estado)
    next_state = o._state_obj.next()
    if next_state.name == o.estado:
        return jsonify({"error": "El pedido ya está en estado final"}), 400

    o.estado = next_state.name
    o._state_obj = next_state

    if o._notifier:
        o._notifier.notify(o.id, o.estado)

    return jsonify(o.to_dict())

@app.put("/pedidos/<order_id>/cancelar")
def cancel_order(order_id: str):
    o = db.orders.get(order_id)
    if o is None:
        return jsonify({"error": "Pedido no encontrado"}), 404

    o._state_obj = state_from_name(o.estado)
    if not o._state_obj.can_cancel():
        return jsonify({"error": "Solo se puede cancelar si está PENDIENTE"}), 400

    o.estado = "CANCELADO"
    if o._notifier:
        o._notifier.notify(o.id, o.estado)

    return jsonify(o.to_dict())

@app.get("/pedidos/<order_id>/exportar")
def export_order(order_id: str):
    o = db.orders.get(order_id)
    if o is None:
        return jsonify({"error": "Pedido no encontrado"}), 404

    formato = request.args.get("formato", "json")
    exporter = get_exporter(o, formato)
    content = exporter.export()

    if (formato or "").lower() in ("texto", "txt", "text"):
        return Response(content, mimetype="text/plain; charset=utf-8")
    return Response(content, mimetype="application/json; charset=utf-8")

if __name__ == "__main__":
    app.run(debug=True)