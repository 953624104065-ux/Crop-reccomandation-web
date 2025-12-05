import pandas as pd

data = {
    "SoilType": [
        "Red Soil", "Black Soil", "Alluvial Soil", "Laterite Soil",
        "Sandy Soil", "Clay Soil", "Peaty Soil", "Saline Soil"
    ],
    "ImageFile": [
        "red_soil.jpg", "black_soil.jpg", "alluvial_soil.jpg", "laterite_soil.jpg",
        "sandy_soil.jpg", "clay_soil.jpg", "peaty_soil.jpg", "saline_soil.jpg"
    ],
    "MainCrop": [
        "Cotton", "Maize", "Rice", "Cashew",
        "Coconut", "Paddy", "Tea", "Barley"
    ],
    "RecommendedIntercrop": [
        "Groundnut", "Turmeric", "Pulses", "Pepper",
        "Green Gram", "Chillies", "Ginger", "Mustard"
    ]
}

df = pd.DataFrame(data)
df.to_csv("soil_dataset.csv", index=False)
print("✅ Dataset saved as soil_dataset.csv")
