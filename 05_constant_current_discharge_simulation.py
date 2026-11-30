capacity = 50.0
start_soc = 0.9
current = 20.0
voltage = 3.7
dt = 60
target_soc = 0.1

total_time = 0
total_discharge_capacity = 0.0
total_discharge_energy = 0.0
delta_capacity = 0
soc_i = start_soc
start_i = 0
i = 0
while soc_i > target_soc:
    i += 1
    soc_i = soc_i - current * dt / (3600 * capacity)
    delta_capacity = current * dt / 3600
    total_discharge_capacity += delta_capacity
    total_discharge_energy += voltage * delta_capacity
    total_time += dt

print("Total discharge Time:", total_time, "s")
print(f"Total discharge Capacity: {total_discharge_capacity:.2f} Ah")
print(f"Total discharge Energy: {total_discharge_energy:.2f} Wh")
    
