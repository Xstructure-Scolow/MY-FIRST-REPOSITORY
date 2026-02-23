# Beam Moment Calculator
# Simply Supported Beam with Central Point Load

# Input values
P = float(input("Enter load (P): "))
L = float(input("Enter beam length (L): "))

# Calculate maximum bending moment
M = (P * L) / 4

# Output result
print("Maximum Bending Moment =", M)