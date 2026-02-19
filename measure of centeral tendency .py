# -------------------------------
# Dataset
# -------------------------------
data = [12, 15, 18, 22, 25, 28, 30, 30, 35, 40]

# -------------------------------
# Mean
# -------------------------------
def calculate_mean(data):
    total = sum(data)
    count = len(data)
    return total / count


# -------------------------------
# Median
# -------------------------------
def calculate_median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    middle = n // 2

    # If number of elements is even
    if n % 2 == 0:
        return (sorted_data[middle - 1] + sorted_data[middle]) / 2
    # If number of elements is odd
    else:
        return sorted_data[middle]


# -------------------------------
# Mode (Handles multiple modes)
# -------------------------------
def calculate_mode(data):
    frequency = {}

    # Count frequency of each value
    for value in data:
        if value in frequency:
            frequency[value] += 1
        else:
            frequency[value] = 1

    max_frequency = max(frequency.values())

    # Find all values with max frequency
    modes = []
    for key in frequency:
        if frequency[key] == max_frequency:
            modes.append(key)

    return modes


# -------------------------------
# Weighted Mean
# -------------------------------
def calculate_weighted_mean(values, weights):
    if len(values) != len(weights):
        return "Error: Lists must be same length"

    total_weight = sum(weights)
    if total_weight == 0:
        return "Error: Total weight cannot be zero"

    weighted_sum = 0
    for i in range(len(values)):
        weighted_sum += values[i] * weights[i]

    return weighted_sum / total_weight


# -------------------------------
# Results
# -------------------------------
print("Dataset:", data)
print("Mean:", calculate_mean(data))
print("Median:", calculate_median(data))
print("Mode:", calculate_mode(data))

# Example for Weighted Mean
values = [10, 20, 30]
weights = [1, 2, 3]

print("\nValues:", values)
print("Weights:", weights)
print("Weighted Mean:", calculate_weighted_mean(values, weights))
