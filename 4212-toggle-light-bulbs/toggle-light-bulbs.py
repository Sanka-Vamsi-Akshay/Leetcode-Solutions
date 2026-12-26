class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbStatus = [False] * 101
        for bulb in bulbs: bulbStatus[bulb] = not bulbStatus[bulb]
        return [idx for idx, st in enumerate(bulbStatus) if st]