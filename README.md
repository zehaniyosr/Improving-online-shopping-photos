🖼️ Image Analysis with OpenAI API and Object Detection
Overview

This project focuses on automated image analysis using the OpenAI API and state-of-the-art computer vision models. The goal is to extract visual information from images, such as person profile, background objects, clothing, and lighting quality, and organize it for further processing.

The workflow combines image prompting, captioning, object detection, segmentation, and image enhancement to improve data quality and analysis accuracy.

🛠️ Features

OpenAI API Integration:

Encode images in base64 and send requests to GPT-4.

Extract textual descriptions of visual features.

Structure responses into categories like profile, background, clothing, and more.

Compare responses with predefined labels using cosine similarity.

Image Prompting & Captioning:

Tested OpenAI image prompting for descriptive captions.

Explored CLIP, BLIP, CLIP Interrogator, SigLIP for generating text descriptions aligned with image content.

Object Detection & Segmentation:

Used Detectron and YOLOv8 for detecting objects and segmenting images.

Detectron preferred for fine-grained segmentation.

Image Quality Enhancement:

Applied ESRGAN to improve image resolution while preserving details, crucial for detection and segmentation tasks.

Advanced Models Exploration:

Tested Florence 2 for a global approach combining prompting, captioning, and object detection.

Explored combinations of Florence 2 with CLIP to enforce category-specific detection.

📁 Outputs

Structured JSON files containing categorized visual information.

Similarity scores comparing model predictions with predefined labels.

✅ Requirements
pip install openai numpy pandas torch torchvision detectron2 opencv-python


(Additional dependencies may be required for BLIP, CLIP, ESRGAN, or Florence 2.)

📌 Usage

Load your images and encode them in base64.

Send requests to the OpenAI API with category instructions.

Optionally, run object detection and segmentation using Detectron or YOLOv8.

Organize results into JSON files for analysis and storage.

⚡ Notes

This project explores multiple image analysis pipelines and demonstrates the integration of AI APIs with classical CV models.

Some models (e.g., Florence 2) generate captions that may not fully align with custom categories, highlighting limitations in general-purpose image prompting.
