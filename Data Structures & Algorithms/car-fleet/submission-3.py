class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        stack = []
        cars = sorted(zip(position, speed), reverse=True)
        for pos, sp in cars:
            tta = (target-pos)/sp
            if not stack or stack[-1] < tta:
                stack.append(tta)
        return len(stack)