'''Can you change the self-parameter inside a class to something else (say 
“harry”). Try changing self to “slf” or “harry” and see the effects. '''

from random import randint
class Train:

    def __init__(slf, trainNo):
        slf.trainNo = trainNo
    
    def bookticket(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getstatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getfareinfo(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}")

t = Train(12399)
t.bookticket("Rampur","Delhi")
t.getstatus()
t.getfareinfo("Rampur","Delhi")

# No effect on changing from self to slf