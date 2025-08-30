import base64
from openai import OpenAI
from dotenv import load_dotenv
import os
from sklearn.metrics.pairwise import cosine_similarity
import json
import numpy as np

# Load environment variables
load_dotenv()

# Set your API key
api_key = os.environ.get("OPEN-AI-API-KEY")
client = OpenAI(api_key=api_key)

# Function to encode image to base64
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

# Define the image path
image_path = "side.jpg"
base64_image = encode_image(image_path)

# Function to get embedding
def get_embedding(text, model="text-embedding-3-small"):
    try:
        text = text.replace("\n", " ")
        embedding = client.embeddings.create(input=[text], model=model).data[0].embedding
        return np.array(embedding).reshape(1, -1)
    except Exception as e:
        print(f"Error getting embedding for text: {text}. Error: {e}")
        return None


# API call to get the response
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": 
                    "Check if the image is a front profile or side profile. Reply with either 'front profile' or 'side profile'. "
                    "Check if the background contains objects or not. Reply with either 'background contains objects' or 'clean background'. "
                    "Check if there is one or more than one person and reply with 'only one person' or 'other persons in the background'. "
                    "Check if the background contains reflection and reply with 'there is a reflection of the model in the mirror' or 'no reflection in the mirror'. "
                    "Check if the lighting is good or bad. "
                    "Check if the background color matches the top or not and reply with 'the top's color matches the background's color ' or 'the top's color doesn't match the background's color'. "
                    "Check if the background color matches the bottom or not and reply with 'the bottom's color matches the background's color ' or 'the bottom's color doesn't match the background's color'. "
                    "Check if the person's arms are spread or aligned and reply with 'arms spread' or 'arms aligned along body'. "
                    "Check if the person's legs are in an A shape or aligned and reply with 'legs spread' or 'legs aligned together'. "
                    "Check if the top clothes are loose or tight and reply with 'loose top' or 'tight top'. "
                    "Check if the bottom clothes are loose or tight and reply with 'loose bottom' or 'tight bottom'. "
                    "Check if the person's hair is long or short and reply with 'long hair ' or 'short hair'. "
                    "Check if the person's hair is up or down and reply with 'hair up' or 'hair down'. "
                    "Check if the person has a bun or not and reply with 'bun' or 'without bun'. "
                    "Check if the person has tattoos and reply with 'has tattoos' or 'doesn't have tattoos'. "
                    "Check the distance between the model and the camera and reply with 'good distance: model 2-3m from camera' or 'bad distance'. "
                    "Check the angle of the camera and reply with 'good angle: camera at 90 degree angle to horizontal' or 'bad angle'."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    },
                },
            ],
        }
    ],
    max_tokens=300,
)

# Define the categories and corresponding labels
categories = {
    "profile": [
        "front profile",
        "side profile"
    ],
    "background_objects": [
        "clean background",
        "background contains objects"
    ],
    "background_humans": [
        "only one person",
        "other persons in the background"
    ],
    "background_reflection": [
        "background contains reflection",
        "background doesn't contain reflection"
    ],
    "lighting": [
        "good lighting",
        "bad lighting"
    ],
    "background_matching_top": [
        "background's color matches the top's color",
        "background's color doesn't match the top's color"
    ],
    "background_matching_bottom": [
        "background's color matches the bottom's color",
        "background's color doesn't match the bottom's color"
    ],
    "arms": [
        "arms spread",
        "arms aligned along body"
    ],
    "legs": [
        "legs spread",
        "legs aligned together"
    ],
    "clothes_top": [
        "loose top",
        "tight top"
    ],
    "clothes_bottom": [
        "loose bottom",
        "tight bottom"
    ],
    "hair_length": [
        "long hair",
        "short hair"
    ],
    "hair_style": [
        "hair up",
        "hair down"
    ],
    "hair_bun": [
        "bun",
        "without bun"
    ],
    "tattoos": [
        "has tattoos",
        "does not have tattoos"
    ],
    "distance": [
        "good distance: model 2-3m from camera",
        "bad distance"
    ],
    "angle":[
        "straight angle towards person",
        "angled view of person"
        
    ]
    
}

# Extract description embeddings from the response
description_embeddings = get_embedding(response.choices[0].message.content.lower())

# Initialize final labels dictionary
final_labels_dict = {}

# Process each category
for category, labels in categories.items():
    scores = []
    for label in labels:
        E = get_embedding(label.lower())
        if E is not None and not np.isnan(E).any():
            similarity_score = cosine_similarity(description_embeddings, E)[0][0]

            if "clothes" in label and "oversized" in response.choices[0].message.content:
                scores.append({"label": "oversized clothes", "similarity": similarity_score})
            else:
                scores.append({"label": label, "similarity": similarity_score})

    if scores:
        best_score = max(scores, key=lambda x: x["similarity"])
        final_labels_dict[category] = best_score["label"]
    else:
        final_labels_dict[category] = "No matching label"

# Prepare organized output
organized_output = ""
for category, label in final_labels_dict.items():
    organized_output += f"{category.capitalize().replace('_', ' ')}: {label}\n"

# Print organized output
print("Final Labels (Organized):")
print(organized_output)

# Save the organized output to a JSON file
output_file = "output_labels.json"
with open(output_file, "w") as json_file:
    json.dump(final_labels_dict, json_file, indent=4)

print(f"Final Labels saved to {output_file}")
