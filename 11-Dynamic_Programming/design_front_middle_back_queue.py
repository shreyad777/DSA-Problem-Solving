from collections import deque


class FrontMiddleBackQueue:

    def __init__(self):
        self.left = deque()
        self.right = deque()

    def balance(self):

        if len(self.left) > len(self.right) + 1:
            self.right.appendleft(self.left.pop())

        elif len(self.left) < len(self.right):
            self.left.append(self.right.popleft())

    def pushFront(self, val):
        self.left.appendleft(val)
        self.balance()

    def pushMiddle(self, val):

        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())

        self.left.append(val)
        self.balance()

    def pushBack(self, val):
        self.right.append(val)
        self.balance()

    def popFront(self):

        if not self.left and not self.right:
            return -1

        if self.left:
            result = self.left.popleft()
        else:
            result = self.right.popleft()

        self.balance()
        return result

    def popMiddle(self):

        if not self.left and not self.right:
            return -1

        if len(self.left) == len(self.right):
            result = self.left.pop()
        else:
            result = self.left.pop()

        self.balance()
        return result

    def popBack(self):

        if not self.left and not self.right:
            return -1

        if self.right:
            result = self.right.pop()
        else:
            result = self.left.pop()

        self.balance()
        return result


q = FrontMiddleBackQueue()

while True:

    print("\n1. Push Front")
    print("2. Push Middle")
    print("3. Push Back")
    print("4. Pop Front")
    print("5. Pop Middle")
    print("6. Pop Back")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        val = int(input("Enter value: "))
        q.pushFront(val)

    elif choice == "2":
        val = int(input("Enter value: "))
        q.pushMiddle(val)

    elif choice == "3":
        val = int(input("Enter value: "))
        q.pushBack(val)

    elif choice == "4":
        print("Removed:", q.popFront())

    elif choice == "5":
        print("Removed:", q.popMiddle())

    elif choice == "6":
        print("Removed:", q.popBack())

    elif choice == "7":
        break

    else:
        print("Invalid choice.")

    print("Queue:", list(q.left) + list(q.right))