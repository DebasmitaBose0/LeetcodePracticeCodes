class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101

        for bulb in bulbs:
            state[bulb] = not state[bulb]

        return [i for i, is_on in enumerate(state) if is_on]