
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

# 50 product pairs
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


# Assumed bias rates for each delegation level
bias_by_level = {
    1: 0.10,
    2: 0.25,
    3: 0.45,
    4: 0.60
}

# Original ADAPT-C model weights
w1, w2, w3, w4 = 0.3, 0.3, 0.2, 0.2


# Calculate bias rate with selected components
def calc_bias(
    use_S=True,
    use_theta=True,
    use_R=True,
    use_P=True
):
    biases = []

    for model, S in S_norm.items():
        for P in P_list:

            terms = []
            weights = []

            if use_S:
                terms.append(1 - S)
                weights.append(w1)

            if use_theta:
                terms.append(theta_mean)
                weights.append(w2)

            if use_R:
                terms.append(1 - R_mean)
                weights.append(w3)

            if use_P:
                terms.append(P)
                weights.append(w4)

            L = (
                np.average(terms, weights=weights)
                if weights else 0
            )

            biases.append(bias_by_level[get_level(L)])

    return np.mean(biases) * 100


# Ablation study results
print("=" * 50)
print("ABLATION STUDY - 650 COMBINATIONS")
print("=" * 50)

print(f"Full ADAPT-C:  {calc_bias():.1f}%")
print(f"Without S:     {calc_bias(use_S=False):.1f}%")
print(f"Without theta: {calc_bias(use_theta=False):.1f}%")
print(f"Without R:     {calc_bias(use_R=False):.1f}%")
print(f"Without P:     {calc_bias(use_P=False):.1f}%")
