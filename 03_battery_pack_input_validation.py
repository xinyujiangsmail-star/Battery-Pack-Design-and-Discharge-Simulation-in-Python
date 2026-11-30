while True:
    cell_voltage = float(input("Enter Cell Voltage:"))
    if cell_voltage <= 0:
        print("Invalid Voltage, please enter again")
        continue
    else:
        break

while True:
    cell_capacity = float(input("Enter Cell Capacity:"))
    if cell_capacity <= 0:
        print("Invalid Capacity, please enter again")
        continue
    else:
        break

while True:
    series = int(input("Enter Cell Series:"))
    if series <= 0:
        print("Invalid series, please enter again")
        continue
    else:
        break

while True:
    parallel = int(input("Enter Cell Parallel:"))
    if parallel <= 0:
        print("Invalid Parallel, please enter again")
        continue
    else:
        break


sum_cell = series * parallel
package_voltage = cell_voltage * series
package_capacity = cell_capacity * parallel
package_energy = package_voltage * package_capacity

print("Cell number", sum_cell)
print(f"Packet Voltage, {package_voltage:.2f}, V")
print(f"Packet Capacity, {package_capacity:.2f}, Ah")
print(f"Packet Energy, {package_energy:.2f}, Wh")
print(f"Packet Energy, {package_energy/1000:.2f}, kWh")







while True:
    voltage = float(input("Enter Voltage: "))

    if voltage > 0:
        break

    print("Invalid Voltage")