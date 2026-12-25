class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [0] * capacity
        self.capacity = capacity
        self.arrlen = 0

    def get(self, i: int) -> int:
        if i < 0 or i >= self.arrlen:
            return -1
        return self.arr[i]


    def set(self, i: int, n: int) -> None:
        self.arr[i] = n


    def pushback(self, n: int) -> None:
        if self.arrlen == self.capacity:
            self.resize()
        self.arr[self.arrlen] = n
        self.arrlen += 1

    def popback(self) -> int:
        if self.arrlen == 0:
            return -1
        self.arrlen -= 1
        return self.arr[self.arrlen]
        
 

    def resize(self) -> None:
        new_capacity = max(1, self.capacity*2)
        newArr = [0] * new_capacity
        for i in range(0, self.arrlen):
            newArr[i] = self.arr[i]
        self.arr = newArr
        self.capacity = new_capacity

    def getSize(self) -> int:
        return self.arrlen
        
    
    def getCapacity(self) -> int:
        return self.capacity
