import time
class Call:
    def __init__(self, caller_name):
        self.name = caller_name
        self.time = time.time()
class Node:
    def __init__(self, call):
        self.call = call
        self.next = None
class CallQueue:
    def __init__(self):
        self.front = None
        self.rear = None
    def new_call(self, caller_name):
        node = Node(Call(caller_name))
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        print(f"New call from {caller_name}")
    def answer_call(self):
        if self.front is None:
            print("No calls waiting.")
            return
        print(f"Agent answered call from {self.front.call.name}")
        self.front = self.front.next
        if self.front is None:
            self.rear = None
    def check_wait_time(self):
        if self.front is None:
            print("Queue empty")
            return
        wait_time = int(time.time() - self.front.call.time)
        print(f"{self.front.call.name} waited {wait_time} seconds")
    def display_queue(self):
        if self.front is None:
            print("Queue empty")
            return
        print("Current Call Queue:")
        temp = self.front
        while temp:
            print(f"- {temp.call.name}")
            temp = temp.next
if __name__ == "__main__":
    queue = CallQueue()

    queue.new_call("Ahmed")
    time.sleep(2)
    queue.new_call("Fares")
    time.sleep(1)
    queue.new_call("Omar")
    time.sleep(1)
    queue.new_call("Sara")
    time.sleep(1)

    queue.new_call("a")
    time.sleep(1)

    queue.new_call("b")
    time.sleep(1)

    queue.new_call("d")
    time.sleep(1)

    print()
    queue.display_queue()
    print()
    queue.check_wait_time()
    print()
    queue.answer_call()
    queue.check_wait_time()

    print()
    queue.display_queue()
    queue.answer_call()
    queue.check_wait_time()

    print()
    queue.display_queue()
    queue.answer_call()
    queue.check_wait_time()

    queue.answer_call()
    queue.check_wait_time()

    queue.answer_call()
    queue.answer_call()
    queue.answer_call()

    queue.answer_call()

