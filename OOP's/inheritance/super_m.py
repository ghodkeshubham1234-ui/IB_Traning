# class a:
#     def work(self):
#         print("Inside  a ")
# class b(a):
#     def work(self):
#         super().work()
#         print("Inside b")
# class c(b):
#     def work(self):
#         super().work()
#         print("Inside c")
# c1=c()
# c1.work()

class a:
    def work(self):
        print("Inside  a ")
class b(a):
    def work(self):
        a.work(self)
        print("Inside b")
class c(b):
    def work(self):
        b.work(self)
        print("Inside c")
c1=c()
c1.work()