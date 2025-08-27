import pandas as pd
import itertools

# Define feature ranges
feature_ranges = {
    "feature_1": (4, 6),
    "feature_2": (6, 8),
    "feature_3": (8, 10)
}

# Read input Excel
df = pd.read_excel("species_data.xlsx")

output_rows = []

# Generate all 3-species combinations
for combo in itertools.combinations(df.to_dict("records"), 3):
    species_names = [c["species"] for c in combo]

    # Calculate averages of features
    avg_features = {}
    in_range = True
    for feature, (low, high) in feature_ranges.items():
        avg = sum(c[feature] for c in combo) / 3
        avg_features[feature] = avg
        if not (low <= avg <= high):
            in_range = False

    # Count traits
    desired_count = sum(c["desired_trait_bool"] for c in combo)
    undesired_count = sum(c["undesired_trait_bool"] for c in combo)

    # Determine flag
    if in_range and undesired_count == 0:
        if desired_count > 0:
            flag = "🟢"
        else:
            flag = "🟡"
    else:
        flag = "🔴"

    output_rows.append({
        "species_set": ", ".join(species_names),
        "avg_feature_1": round(avg_features["feature_1"], 2),
        "avg_feature_2": round(avg_features["feature_2"], 2),
        "avg_feature_3": round(avg_features["feature_3"], 2),
        "desired_count": desired_count,
        "undesired_count": undesired_count,
        "flag": flag
    })

# Convert to DataFrame
output_df = pd.DataFrame(output_rows)

# Custom sort order for flags
flag_order = {"🟢": 0, "🟡": 1, "🔴": 2}

# Sort by desired_count (descending), then flag order
output_df = output_df.sort_values(
    by=["desired_count", "flag"],
    ascending=[False, True],
    key=lambda col: col.map(flag_order) if col.name == "flag" else col
)

# Save as CSV
output_df.to_csv("species_output.csv", index=False)

print("species_output.csv generated successfully!")
