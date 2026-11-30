cell_voltage = float(input("Enter Cell Voltage:"))
cell_capacity = float(input("Enter Cell Capacity:"))

series = int(input("Enter Cell Series:"))
parallel = int(input("Enter Cell Parallel:"))


sum_cell = series * parallel
package_voltage = cell_voltage * series
package_capacity = cell_capacity * parallel
package_energy = package_voltage * package_capacity

print("Cell number", sum_cell)
print(f"Packet Voltage, {package_voltage:.2f}, V")
print(f"Packet Capacity, {package_capacity:.2f}, Ah")
print(f"Packet Energy, {package_energy:.2f}, Wh")
print(f"Packet Energy, {package_energy/1000:.2f}, kWh")