cell_voltage = 3.7
cell_capacity = 5.0

series = 96
parallel = 3

sum_cell = series * parallel
package_voltage = cell_voltage * series
package_capacity = cell_capacity * parallel
package_energy = package_voltage * package_capacity

print("Cell number", sum_cell)
print("Packet Voltage",package_voltage, "V")
print("Packet Capacity", package_capacity, "Ah")
print("Packet Energy", package_energy, "Wh")
print("Packet Enengy", package_energy/1000, "kWh")