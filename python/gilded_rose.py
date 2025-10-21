# -*- coding: utf-8 -*-
# Refactored version of Gilded Rose Kata (Python)

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return f"{self.name}, {self.sell_in}, {self.quality}"


# -------------------------------
# Base Strategy Class
# -------------------------------
class ItemUpdater:
    def __init__(self, item):
        self.item = item

    def update(self):
        self.update_quality()
        self.update_sell_in()
        self.handle_expired()

    def update_quality(self):
        pass

    def update_sell_in(self):
        self.item.sell_in -= 1

    def handle_expired(self):
        pass

    def increase_quality(self, amount=1):
        self.item.quality = min(50, self.item.quality + amount)

    def decrease_quality(self, amount=1):
        self.item.quality = max(0, self.item.quality - amount)


# -------------------------------
# Item Type Implementations
# -------------------------------
class NormalItem(ItemUpdater):
    def update_quality(self):
        self.decrease_quality(1)

    def handle_expired(self):
        if self.item.sell_in < 0:
            self.decrease_quality(1)


class AgedBrie(ItemUpdater):
    def update_quality(self):
        self.increase_quality(1)

    def handle_expired(self):
        if self.item.sell_in < 0:
            self.increase_quality(1)


class Sulfuras(ItemUpdater):
    def update(self):
        # Legendary item: never changes
        pass


class BackstagePass(ItemUpdater):
    def update_quality(self):
        if self.item.quality < 50:
            self.increase_quality(1)
            if self.item.sell_in < 11:
                self.increase_quality(1)
            if self.item.sell_in < 6:
                self.increase_quality(1)

    def handle_expired(self):
        if self.item.sell_in < 0:
            self.item.quality = 0


class Conjured(ItemUpdater):
    def update_quality(self):
        self.decrease_quality(2)

    def handle_expired(self):
        if self.item.sell_in < 0:
            self.decrease_quality(2)


# -------------------------------
# Main GildedRose Class
# -------------------------------
class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            updater = self._get_updater(item)
            updater.update()

    def _get_updater(self, item):
        """Factory method to select appropriate updater based on item name."""
        name = item.name
        if "Aged Brie" in name:
            return AgedBrie(item)
        elif "Backstage passes" in name:
            return BackstagePass(item)
        elif "Sulfuras" in name:
            return Sulfuras(item)
        elif "Conjured" in name:
            return Conjured(item)
        else:
            return NormalItem(item)
