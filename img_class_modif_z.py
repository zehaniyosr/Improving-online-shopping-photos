import base64
from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

# Set your API key
apikey = os.environ.get("OPEN-AI-API-KEY")
print(apikey)
api_key = apikey
client = OpenAI(
    organization=os.environ.get("organization"),
    api_key=api_key
)

image_path = "side.jpg"

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

base64_image = encode_image(image_path)
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": 
                    "Check if the image is a front profile or side profile. Reply with either 'front profile' or 'side profile'. "
                    "Check if the background contains objects or not. Reply with either 'background contains objects' or 'clean background'. "
                    "Check if there is one or more than one person and reply with 'only one person:model' or 'other persons in the background'. "
                    "Check if the background contains reflection and reply with 'there is a reflection of the model in the mirror' or 'no reflection in the mirror'. "
                    "Check if the lighting is good or bad. "
                    "Check if the background color matches the top or not and reply with 'the top's color matches the background's color ' or 'the top's color doesn't match the background's color'. "
                    "Check if the background color matches the top or not and reply with 'the bottom's color matches the background's color ' or 'the bottom's color doesn't match the background's color'. "
                    "Check if the person is too close to the camera or not. "
                    "Describe the way clothes are worn in detail. Use 'fit' or 'oversized' adjectives. "
                    "Check if the person has tattoos and reply with 'has tattoos' or 'doesn't have tattoos'. "
                    "Check if the person's hair is long or short and reply with 'long hair ' or 'short hair'. "
                    "Check if the person's hair is up or down and reply with 'hair up' or 'hair down'. "
                    "Check if the person has a bun or not and reply with 'bun' or 'without bun'. "
                    "Check if the person's body posture is straight or not and reply with 'straight body posture' or 'not straight body posture'. "
                    "Check if the person's arms are spread or aligned and reply with 'arms spread' or 'arms aligned along body'. "
                    "Check if the person's legs are in an A shape or aligned and reply with 'legs spread' or 'legs aligned together'. "
                    "Check if the top clothes are loose or tight and reply with 'loose top' or 'tight top'. "
                    "Check if the bottom clothes are loose or tight and reply with 'loose bottom' or 'tight bottom'. "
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

texts = [
    "front profile",
    "side profile",
    "clean background",
    "background contains objects",
    "background contains humans other than the model",
     "background doesn't contain humans other than the model",
    "background contains reflection",
     "background doesn't contain reflection",
    "good lighting",
    "bad lighting",
    "background's color matches the top's color ",
    "background's color doesn't match the top's color",
    "background's color matches the bottom's color",
    "background's color doesn't match the bottom's color",
    "loose top",
    "tight top",
    "loose bottom",
    "tight bottom",
    "has tattoos",
    "does not have tattoos",
    "long hair",
    "short hair",
    "hair up ",
    "hair down",
    " bun",
    " without bun",
    "straight body posture",
    "not straight body posture",
   "arms spread",
    "arms aligned along body",
    "legs spread ",
    "legs aligned together",
    "good distance:model 2-3m from camera",
    "bad distance",
    "good angle:camera at 90 degree angle to horizontal",
    "bad angle"
]

def get_embedding(text, model="text-embedding-3-small"):
    text = text.replace("\n", " ")
    return client.embeddings.create(input=[text], model=model).data[0].embedding

print(response)
description_embeddings = get_embedding(response.choices[0].message.content.lower())

backgrounds = []
clothes = []
distances = []
poses = []
tattoos = []
hair = []
posture = []
photo_techniques = []
humans_in_background = []
arms = []
legs = []
profiles = []

for t in texts:
    if "background" in t:
        backgrounds.append(t)
    if "clothes" in t:
        clothes.append(t)
    if "pose" in t:
        poses.append(t)
    if "distance" in t:
        distances.append(t)
    if "tattoos" in t:
        tattoos.append(t)
    if "hair" in t or "bun" in t:
        hair.append(t)
    if "posture" in t or "arms" in t or "legs" in t:
        posture.append(t)
    if "model" in t or "camera" in t:
        photo_techniques.append(t)
    if "humans in background" in t:
        humans_in_background.append(t)
    if "arms" in t:
        arms.append(t)
    if "legs" in t:
        legs.append(t)
    if "profile" in t:
        profiles.append(t)
embeddings = []

criterias = [backgrounds, clothes, distances, poses, tattoos, hair, posture, photo_techniques, humans_in_background, arms, legs,profiles]
print(criterias)
final_labels = []
for c in criterias:
    scores = []
    labels = []
    for b in c:
        E = get_embedding(b.lower())
        embeddings.append(E)
        similarity_score = cosine_similarity([description_embeddings], [E])[0][0]

        if "clothes" in b and "oversized" in response.choices[0].message.content:
            scores.append({"label": "oversized clothes", "similarity": similarity_score})
        else:
            scores.append({"label": b, "similarity": similarity_score})
    best_score = max(scores, key=lambda x: x["similarity"])
    print(best_score)
    final_labels.append(best_score["label"])

#print(final_labels)

# Prepare organized output
organized_output = ""
for category, label in final_labels_dict.items():
    organized_output += f"{category.capitalize().replace('_', ' ')}: {label}\n"

# Print organized output
print("Final Labels (Organized):")
print(organized_output)

# Save the organized output to a JSON file
with open("output_labels.json", "w") as json_file:
    json.dump(final_labels_dict, json_file, indent=4)

print("Final Labels (JSON):")
print(json.dumps(final_labels_dict, indent=4))
