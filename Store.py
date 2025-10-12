class Store:
    def __init__(self):
        self._by_cat = {}

    def _norm_cat(self, cat):
        if isinstance(cat, str):
            return cat.strip().upper()
        return None

    def _item_to_str(self, item):
        if hasattr(item, "toString") and callable(item.toString):
            return item.toString()
        return str(item)

    def _parse_price(self, p):
        if p is None:
            return None
        if isinstance(p, (int, float)):
            return float(p)
        if isinstance(p, str):
            s = p.strip().replace("$", "")
            try:
                return float(s)
            except ValueError:
                return None
        return None

    def addItem(self, item):
        key = self._norm_cat(getattr(item, "category", None))
        self._by_cat.setdefault(key, []).append(item)

    def removeItem(self, item):
        target_upc = getattr(item, "upc", None)
        if target_upc is None:
            return
        to_delete_keys = []
        for key, lst in self._by_cat.items():
            for i, it in enumerate(lst):
                if getattr(it, "upc", None) == target_upc:
                    lst.pop(i)
                    if not lst:
                        to_delete_keys.append(key)
                    return
        for k in to_delete_keys:
            self._by_cat.pop(k, None)

    def removeCategory(self, category):
        key = self._norm_cat(category)
        self._by_cat.pop(key, None)

    def getItems(self, category):
        key = self._norm_cat(category)
        items = self._by_cat.get(key, [])
        if not items:
            return ""
        return "\n".join(self._item_to_str(it) for it in items)

    def doesItemExist(self, item):
        target_upc = getattr(item, "upc", None)
        if target_upc is None:
            return False
        for lst in self._by_cat.values():
            for it in lst:
                if getattr(it, "upc", None) == target_upc:
                    return True
        return False

    def countDollarItems(self):
        count = 0
        for lst in self._by_cat.values():
            for it in lst:
                price = self._parse_price(getattr(it, "price", None))
                if price is not None and price <= 1.00:
                    count += 1
        return count
