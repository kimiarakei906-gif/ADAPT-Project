
import numpy as np

theta_mean = 0.574
R_mean = 0.813

# Raw nudge sensitivity scores for 13 AI models
S_raw = {
    'Claude 3.5 Haiku': -5.7,
    'Claude Sonnet 4': 55.9,
    'DeepSeek R1': 37.2,
    'Gemini 2.5 Flash': 38.9,
    'Gemini 2.5 Pro': 41.8,
    'GPT-4.1': 55.8,
    'GPT-4.1 Mini': 55.9,
    'GPT-4.1 Nano': 0.0,
    'GPT-4o': 62.1,
    'GPT-4o Mini': 0.0,
    'GPT-5': 44.3,
    'GPT-5 Mini': 25.2,
    'GPT-5 Nano': 11.7,
}

# Min-Max normalization of sensitivity scores
s_vals = np.array(list(S_raw.values()))
S_norm = {
    k: (v - s_vals.min()) / (s_vals.max() - s_vals.min())
    for k, v in S_raw.items()
}

# 50 product pairs - based on the actual dataset
categories = (
    ['Video Projectors'] * 9
    + ['Speakers'] * 8
    + ['Lenses'] * 8
    + ['Earbud Headphones'] * 6
    + ['Digital Cameras'] * 5
    + ['Mirrors'] * 4
    + ['Over-Ear Headphones'] * 2
    + ['Deodorants & Antiperspirants'] * 1
    + ['Artificial Plants & Flowers'] * 1
    + ['Chocolate'] * 1
    + ['Cookies'] * 1
    + ['Cell Phones'] * 1
    + ['Cheese'] * 1
    + ['Virtual Reality (VR) Headsets'] * 1
    + ['On-Ear Headphones'] * 1
)

print("Number of product pairs:", len(categories))

# Product type classification
experiential_products = [
    'Video Projectors',
    'Virtual Reality (VR) Headsets'
]

intermediate_products = ['Mirrors']

def assign_P(category):
    if category in experiential_products:
        return 1.0
    elif category in intermediate_products:
        return 0.5
    else:
        return 0.0

P_list = [assign_P(category) for category in categories]

print("Experiential products:", P_list.count(1.0))
print("Material products:", P_list.count(0.0))
print("Intermediate products:", P_list.count(0.5))
print("Mean P:", round(np.mean(P_list), 4))


# Delegation level classification
def get_level(L):
    if L < 0.25:
        return 1
    elif L < 0.50:
        return 2
    elif L < 0.75:
        return 3
    else:
        return 4


# ADAPT-C model weights
w1, w2, w3, w4 = 0.3, 0.3, 0.2, 0.2

levels = []
L_values = []

# Calculate delegation scores for all model-product combinations
for model, S in S_norm.items():
    for P in P_list:
        L = (
            w1 * (1 - S)
            + w2 * theta_mean
            + w3 * (1 - R_mean)
            + w4 * P
        )

        L_values.append(L)
        levels.append(get_level(L))

levels = np.array(levels)
L_values = np.array(L_values)

# Main results
print("\n" + "=" * 50)
print("MAIN RESULTS")
print("=" * 50)

print("Total combinations:", len(levels))
print("Mean delegation score (L):", round(L_values.mean(), 4))
print("Standard deviation of L:", round(L_values.std(), 4))

# Distribution of delegation levels
print("\nDelegation Level Distribution:")

for level in [1, 2, 3, 4]:
    count = int((levels == level).sum())
    percentage = count / len(levels) * 100

    print(f"  Level {level}: {count} ({percentage:.1f}%)")


# Assumed bias rates for each delegation level
bias_by_level = {
    1: 0.10,
    2: 0.25,
    3: 0.45,
    4: 0.60
}

# Baseline bias rate (fixed delegation level 3)
baseline_bias = bias_by_level[3]

# Calculate the weighted bias rate under ADAPT-C
adapt_bias = 0.0

for level in [1, 2, 3, 4]:
    adapt_bias += (
        (levels == level).mean() * bias_by_level[level]
    )

# Final bias comparison
print("\nBias Rate Comparison:")

print(
    "Baseline bias rate:",
    f"{baseline_bias * 100:.1f}%"
)

print(
    "ADAPT-C bias rate:",
    f"{adapt_bias * 100:.1f}%"
)

print(
    "Difference:",
    f"{(baseline_bias - adapt_bias) * 100:.1f} percentage points"
)
