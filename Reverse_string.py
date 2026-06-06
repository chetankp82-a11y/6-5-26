class Reverse:
    def __init__(self,s):
        self.s = s
    def reverse_words(self):
        t = self.s.split()
        u = t[::-1]
        v = " ".join(u)
        return v
    
user_input = input("Enter a string:")
obj = Reverse(user_input)
print("Reversed String is: ",obj.reverse_words())