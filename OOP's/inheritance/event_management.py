class event:
    def __init__(self,event_name,base_price):
        self.event_name=event_name
        self.base_price=base_price

    def total_cost(self):
        return self.base_price
    def invois_display(self):
        print(f"""    Invoice
        
                Event Name ={self.event_name}
                Base Price ={self.base_price}""")
class corporate_event(event):
    def __init__(self, event_name, base_price,catering_cost):
        super().__init__(event_name, base_price)
        self.catering_cost=catering_cost
    def total_cost(self):
        return self.base_price + self.catering_cost
    def invois_display(self):
        #return super().invois_display()
        print(f"""
              Event Name ={self.event_name}
              Base Price ={self.base_price}
              Catering Cost ={self.catering_cost}
             Total ={self.total_cost()}
              """)
class consert_event(event):
     def __init__(self, event_name, base_price,artist_charge):
            super().__init__(event_name, base_price)
            self.artist_charge=artist_charge
     def total_cost(self):
        total=self.base_price + self.artist_charge
        tax_amount=total / 12
        total+=tax_amount
        return (total,tax_amount)
     def invois_display(self):
         #return super().invois_display()
        print(f"""
                  Event Name ={self.event_name}
                  Base Price ={self.base_price}
                  Artist Charge ={self.artist_charge}
                  Tax Amount ={self.total_cost()[1]}
                 Total ={self.total_cost()}
                  """)
event_name=input("Enter event name :")
base_price=int(input("Enter base price :"))
print("Event type -- 1=")
artist_charge=int(input("Enter Artist Charges :"))
catering_cost=int(input("Enter Catering Cost :"))
