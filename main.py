import time

# initialize total energy (in watt-hours)
total_energy = 0  

print("Smart Meter Simulation Started...\n")

while True:
    try:
        # input voltage and resistance
        V = float(input("Enter Voltage (V): "))
        R = float(input("Enter Resistance (Ohm): "))

        # calculate current and power
        I = V / R
        P = V * I   # or V^2 / R

        print(f"Current (I): {I:.2f} A")
        print(f"Power (P): {P:.2f} W")

        # simulate 1 second usage
        time.sleep(1)

        # energy = power × time (in hours)
        energy = P * (1/3600)   # for 1 second
        total_energy += energy

        print(f"Energy Consumed: {total_energy:.4f} Wh\n")

    except ZeroDivisionError:
        print("Resistance cannot be zero!\n")
    except ValueError:
        print("Invalid input! Enter numeric values.\n")
