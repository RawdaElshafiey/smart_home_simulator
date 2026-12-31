
#Calculate daily life energy
def daily_energy (watt , hours):
    return (watt * hours) / 1000

#Calculate wewkly life energy
def weekly_energy (daily):
     return (daily * 7)


while True:
    device_name = input("Enter device name (Type 'done' when you finish adding devices): ")

    if "done" in device_name.lower():  
        break


watt = float(input("Enter watt:"))
hours = float(input("Enter usage hours:"))

device = {
    "Device Name": device_name,
    "Watt": watt,
    "Usage Hours": hours
}

daily = daily_energy(watt , hours)
weekly = weekly_energy(daily)


print (daily)
print(weekly)


