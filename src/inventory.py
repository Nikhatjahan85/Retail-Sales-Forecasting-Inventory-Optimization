import numpy as np

def inventory_policy(pred, on_hand):
    demand = np.mean(pred)
    safety_stock = 1.65 * np.std(pred)
    reorder_point = demand + safety_stock

    order_qty = max(0, reorder_point - on_hand)

    return {
        "demand": demand,
        "safety_stock": safety_stock,
        "reorder_point": reorder_point,
        "order_quantity": order_qty
    }