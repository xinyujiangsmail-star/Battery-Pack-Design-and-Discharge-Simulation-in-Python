i = 1
sum_normal = 0
sum_overvoltage = 0
sum_undervoltage = 0
sum_voltage = 0

for i in range (1, 7):
    cell_voltage_i = float(input(f"Enter Cell {i} Voltage:"))
    
    sum_voltage += cell_voltage_i
    
    if 2.5 <= cell_voltage_i <= 4.2:
        sum_normal += 1
    elif 2.5 > cell_voltage_i:
        sum_undervoltage += 1
    elif 4.2 < cell_voltage_i:
        sum_overvoltage += 1

print(f"Sum Voltage: {sum_voltage:.2f} V")
print(f"Status Normal: {sum_normal}")
print("Status Overvoltage:", sum_overvoltage)
print("Status Undervoltage:", sum_undervoltage)
print(f"Average Voltage: {sum_voltage / 6:.2f}V")


