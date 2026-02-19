class Parkingspot:
 lot_name = "City Center Parking"
 max_vehicles = 3
 total_spots = 0
def __init__(self, spot_number, level):
  self.spot__number = spot_number
  self.level = level
  self.vehicles = []
  ParkingSpot.total_spots = ParkingSpot.total_spots + 1
def park_vehicle(self, plate):
  self.vehicles.append(plate)
  if len(self.vehicles) < ParkingSpot.max_vehicles:
    print(f"Parked vehicle {plate} at Spot {self.spot_number}")   
  else:
    print('Spot is full')
def remove_vehicle(self, plate):
  if plate in self.vehicles:
    self.vehicles.remove(plate)
    print(f"Removed vehicle {plate}  from spot {self.spot_number}")
  else:
    print('Vehicle not found')
def display_spot(self):
  print(f"Spot {self.spot_number} on level {self.level} at {ParkingSpot.lot_name}")
  spot1 = ParkingSpot(42, "B2")
print(f"Total spots: {ParkingSpot.total_spots}")




  

