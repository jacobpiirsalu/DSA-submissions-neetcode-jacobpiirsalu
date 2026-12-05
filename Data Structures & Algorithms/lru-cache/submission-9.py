from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            #move to front
            self.cache.move_to_end(key) #move item to MRU (end)
            self.cache[key] = value
        
        else:
            if self.size+1 <= self.capacity:
                self.cache[key] = value #sets to end by default
            else:
                self.cache.popitem(last=False) #remove LRU (first is oldest)
                self.cache[key] = value
            self.size+=1
        
