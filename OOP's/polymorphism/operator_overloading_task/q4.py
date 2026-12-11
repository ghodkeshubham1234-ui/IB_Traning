"""
create a parent class employee with a method work ()
create  child classes developer and trainer and override the methods
"""
class employee:
    def work(self):
        print("employee is working")
class developer(employee):
    def work(self):
        print("developer is working")
class trainer(employee):
    def work(self):
        print("Trainer working")
t=trainer()
t.work()
d=developer()
d.work()