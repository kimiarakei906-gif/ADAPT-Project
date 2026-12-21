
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
    model: (score - s_vals.min()) / (s_vals.max() - s_vals.min())
    for model, score in S_raw.items()
}

# 50 product pairs based on the actual dataset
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


# Weight sensitivity analysis - five scenarios
scenarios = [
    (0.25, 0.25, 0.25, 0.25),
    (0.30, 0.30, 0.20, 0.20),
    (0.40, 0.30, 0.20, 0.10),
    (0.30, 0.40, 0.20, 0.10),
    (0.40, 0.20, 0.20, 0.20),
]

print("=" * 60)
print("WEIGHT SENSITIVITY ANALYSIS")
print("50 product pairs, 13 AI models, 650 combinations")
print("=" * 60)

for i, (w1, w2, w3, w4) in enumerate(scenarios, 1):

    levels = []

    for model, S in S_norm.items():
        for P in P_list:

            L = (
                w1 * (1 - S)
                + w2 * theta_mean
                + w3 * (1 - R_mean)
                + w4 * P
            )

            levels.append(get_level(L))

    levels = np.array(levels)

    print(
        f"\nScenario {i}: "
        f"w1={w1}, w2={w2}, w3={w3}, w4={w4}"
    )

    for level in [1, 2, 3, 4]:

        count = int((levels == level).sum())
        percentage = count / len(levels) * 100

        print(
            f"  Level {level}: "
            f"{count} ({percentage:.1f}%)"
        )

    print(f"  Total combinations: {len(levels)}")
