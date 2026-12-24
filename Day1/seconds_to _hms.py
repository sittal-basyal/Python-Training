seconds = int(input("Enter seconds: "))

# seconds into hours 
# x seconds / 60 = minutes / 60 gives hours so x/3600 but we dont want after decimal as anything after decimal will denote incomplete hours  so we use x//3600

hours = seconds // 3600

# seconds into minutes 
# x seconds / 60 = minutes but we also need to keep into account not every second is meant to be changed into second , as first hour needs to be deducted and then remaining seconds will be counted as minutes so seconds%3600 gives thge remaining seconds and //60 gives the minutes (complete one)
minutes = (seconds % 3600) // 60

# seconds into seconds 
# we know that 1 min = 60 sec , so anything that is less than 60 sec will not be counted as minute so whats left ? Its seconds 
remaining_seconds = seconds % 60

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", remaining_seconds)



