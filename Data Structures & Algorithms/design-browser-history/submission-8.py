class ListNode:
    def __init__(self, homepage: str, prev=None, next = None):
        self.homepage = homepage
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = ListNode(homepage)

    def visit(self, url: str) -> None:
        self.head.next = ListNode(url, self.head)
        self.head = self.head.next

    def back(self, steps: int) -> str:
        while self.head.prev and steps > 0:
            steps -= 1
            self.head = self.head.prev
        return self.head.homepage

    def forward(self, steps: int) -> str:
        while self.head.next and steps > 0:
            steps -= 1
            self.head = self.head.next
        return self.head.homepage
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)