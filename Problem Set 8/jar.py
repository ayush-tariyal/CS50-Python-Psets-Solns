class Jar:
    def __init__(self, capacity=12):
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self.size
        
    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError
        self._size += n

    def withdraw(self, n):
        if n > self._size:
            raise ValueError
        
        print("Nom nom nom")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity
    
    @capacity.setter
    def capacity(self, capacity):
        if type(capacity) == type("a") or capacity < 0:
            raise ValueError ("Invalid Capacity input")
        self._capacity = capacity

    @property
    def size(self):
        return self._size
        

# creating Jar instance
jar = Jar()
jar.capacity = 12

# deposit 8 cookies
jar.deposit(8)

# withdrawing 5 cookies
jar.withdraw(5)
print(jar)