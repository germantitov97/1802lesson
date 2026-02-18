# 1
smokers = {"John Smith", "Maya Levi", "Noam Cohen", "Liam Patel"}
ride_bikes = {"Maya Levi", "Omer Halevi", "Liam Patel"}
ride_motorcycles = {"John Smith", "Noam Cohen", "Rina Gold"}
likes_skyjump = {"John Smith", "Rina Gold", "Dina Bar"}
suspects = {"John Smith","Maya Levi","Noam Cohen","Liam Patel","Omer Halevi","Rina Gold","Dina Bar"}
suspects_2 = suspects & smokers
suspects_3 = suspects_2 & likes_skyjump
print("Suspects:", {"John Smith","Maya Levi","Noam Cohen","Liam Patel","Omer Halevi","Rina Gold","Dina Bar"})
print("\nClues:")
print("1) The suspect SMOKES", suspects & smokers )
print("2) The suspect likes SKYDIVING", suspects_2 & likes_skyjump )
print("3) The suspect rides a BIKE or a MOTORCYCLE", suspects_3 & (ride_bikes | ride_motorcycles ))
print()
# 2


smokers = {"Avi Ron", "Sara Kim", "Ben Azulay", "Nina Fox"}
ride_bikes = {"Sara Kim", "Tom Green", "Nina Fox"}
ride_motorcycles = {"Avi Ron", "Ben Azulay", "Nina Fox", "Eli Stone"}
likes_skyjump = {"Avi Ron", "Nina Fox", "Sara Kim", "Dana Wolf"}
suspects = {"Avi Ron","Sara Kim","Ben Azulay","Nina Fox","Tom Green","Eli Stone","Dana Wolf"}
suspects_2 = suspects & (ride_bikes | ride_motorcycles)
suspects_3 = suspects_2 & smokers
suspects_4 = suspects_3 & likes_skyjump
suspects_rideisboth = ride_motorcycles & ride_bikes
print("Suspects:", {"Avi Ron","Sara Kim","Ben Azulay","Nina Fox","Tom Green","Eli Stone","Dana Wolf"})
print("\nClues:")
print("1) The suspect rides a BIKE or a MOTORCYCLE", suspects & (ride_bikes | ride_motorcycles ))
print("2) The suspect SMOKES", suspects_2 & smokers )
print("3) The suspect likes SKYDIVING", suspects_3 & likes_skyjump )
print("4) The suspect is NOT someone who rides BOTH bike AND motorcycle", (suspects_4 - suspects_rideisboth) )
# print("The suspect is:", (ride_bikes | ride_motorcycles) & smokers & likes_skyjump - (ride_motorcycles & ride_bikes))