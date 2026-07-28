"""A simple session-based cart for building a booking before checkout."""
from decimal import Decimal
from menu.models import MenuItem

CART_SESSION_KEY = "akara_cart"


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if cart is None:
            cart = self.session[CART_SESSION_KEY] = {}
        self.cart = cart

    def add(self, menu_item, quantity=1):
        item_id = str(menu_item.id)
        if item_id in self.cart:
            self.cart[item_id]["quantity"] += quantity
        else:
            self.cart[item_id] = {
                "quantity": quantity,
                "price": str(menu_item.price),
                "name": menu_item.name,
            }
        self.save()

    def update(self, menu_item_id, quantity):
        item_id = str(menu_item_id)
        if item_id in self.cart:
            if quantity <= 0:
                self.remove(item_id)
            else:
                self.cart[item_id]["quantity"] = quantity
                self.save()

    def remove(self, menu_item_id):
        item_id = str(menu_item_id)
        if item_id in self.cart:
            del self.cart[item_id]
            self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.save()

    def save(self):
        self.session[CART_SESSION_KEY] = self.cart
        self.session.modified = True

    def __iter__(self):
        item_ids = self.cart.keys()
        menu_items = MenuItem.objects.filter(id__in=item_ids)
        items_map = {str(item.id): item for item in menu_items}
        for item_id, data in self.cart.items():
            menu_item = items_map.get(item_id)
            if not menu_item:
                continue
            price = Decimal(data["price"])
            quantity = data["quantity"]
            yield {
                "menu_item": menu_item,
                "quantity": quantity,
                "price": price,
                "subtotal": price * quantity,
            }

    def __len__(self):
        return sum(item["quantity"] for item in self.cart.values())

    def total_price(self):
        return sum(Decimal(item["price"]) * item["quantity"] for item in self.cart.values())
