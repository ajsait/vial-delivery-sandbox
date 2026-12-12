PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
MEMBER_DISCOUNT_PERCENT = 10


def checkout(cart, member=False):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents.

    With member=True, items (not shipping) get MEMBER_DISCOUNT_PERCENT off and
    the result gains a "discount" key; the default result has no such key.
    """
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    if not member:
        return {"items": items, "shipping": shipping, "total": items + shipping}
    # Members get 10% off items only (never shipping); integer cents, half-up.
    discount = (items * MEMBER_DISCOUNT_PERCENT + 50) // 100
    return {"items": items, "shipping": shipping, "discount": discount, "total": items + shipping - discount}
