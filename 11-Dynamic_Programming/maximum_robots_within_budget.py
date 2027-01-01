from collections import deque


class Solution:

    def maximumRobots(self, chargeTimes, runningCosts, budget):

        queue = deque()
        left = 0
        total = 0
        result = 0

        for right in range(len(chargeTimes)):

            total += runningCosts[right]

            # Maintain decreasing charge times
            while queue and chargeTimes[queue[-1]] <= chargeTimes[right]:
                queue.pop()

            queue.append(right)

            # Shrink window if budget is exceeded
            while queue and chargeTimes[queue[0]] + (right - left + 1) * total > budget:

                if queue[0] == left:
                    queue.popleft()

                total -= runningCosts[left]
                left += 1

            result = max(result, right - left + 1)

        return result


chargeTimes = list(map(int, input("Enter charge times: ").split()))
runningCosts = list(map(int, input("Enter running costs: ").split()))
budget = int(input("Enter budget: "))

solution = Solution()

if len(chargeTimes) != len(runningCosts):
    print("Both arrays must have equal length.")
else:
    print("Maximum Robots:", solution.maximumRobots(
        chargeTimes, runningCosts, budget
    ))