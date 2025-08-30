import json
import os
from PIL import Image

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

import clip
from transformers import CLIPProcessor, CLIPModel
from tqdm import tqdm

# Path to your JSON and image dataset
json_path = 'dataset/annotation.json'
image_path = 'C:/Users/yosrg/Downloads/STAGE2/preprocess/'

# Load data from JSON
with open(json_path, 'r') as f:
    input_data = json.load(f)

# Load the CLIP model and processor
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

# Choose computation device
device = "cpu"

# Load pre-trained CLIP model
model, preprocess = clip.load("ViT-B/32", device=device, jit=False)


# Define a custom dataset class
class ImageTitleDataset(torch.utils.data.Dataset):
    def __init__(self, list_image_path, list_txt, device=device):
        self.image_path = list_image_path
        self.title = clip.tokenize(list_txt).to(device)  # Tokenize text using CLIP's tokenizer

    def __len__(self):
        return len(self.image_path)

    def __getitem__(self, idx):
        img_path = self.image_path[idx]
        image = preprocess(Image.open(img_path).convert('RGB'))#.unsqueeze(0)  # Preprocess image
        return image, self.title[idx]

# Create dataset and dataloader
list_image_path = [os.path.join(image_path, item['image']) for item in input_data]
list_txt = [item['text'] for item in input_data]

dataset = ImageTitleDataset(list_image_path, list_txt, device=device)
train_dataloader = DataLoader(dataset, batch_size=32, shuffle=True) #changed batch size from 1000 to 32

# Function to convert model's parameters to FP32 format
def convert_models_to_fp32(model):
    for p in model.parameters():
        p.data = p.data.float()
        if p.grad is not None:
            p.grad.data = p.grad.data.float()

# Prepare the optimizer
optimizer = torch.optim.Adam(model.parameters(), lr=5e-5, betas=(0.9, 0.98), eps=1e-6, weight_decay=0.2)

# Specify the loss function
loss_img = nn.CrossEntropyLoss()
loss_txt = nn.CrossEntropyLoss()

# Train the model
num_epochs = 30
for epoch in range(num_epochs):
    pbar = tqdm(train_dataloader, total=len(train_dataloader))
    for batch in pbar:
        optimizer.zero_grad()

        images, texts = batch
        images = images.to(device)
        texts = texts.to(device)

        # Forward pass
        logits_per_image, logits_per_text = model(images, texts)

        # Compute loss
        ground_truth = torch.arange(len(images), dtype=torch.long, device=device)
        total_loss = (loss_img(logits_per_image, ground_truth) + loss_txt(logits_per_text, ground_truth)) / 2

        # Backward pass and optimization
        total_loss.backward()
        optimizer.step()

        pbar.set_description(f"Epoch {epoch}/{num_epochs}, Loss: {total_loss.item():.4f}")
