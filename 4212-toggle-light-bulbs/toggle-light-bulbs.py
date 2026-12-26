class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb = set()
        for b in bulbs:
            if b in bulb: bulb.remove(b)
            else: bulb.add(b)
        return sorted(list(bulb))