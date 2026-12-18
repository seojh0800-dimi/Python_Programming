# AI 모듈
# - 파인 튜닝한 이미지 분류 모델로 이미지를 뽀로로 / 크롱 / 포비로 분류

import os
import spaces
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.abspath(
    os.path.join(BASE_DIR, "..", "14_ai", "model", "my_image_model")
)

classifier = pipeline("image-classification", model=MODEL_DIR, device = "cuda")

@spaces.GPU
def classify(image):
    result = classifier()(image, top_k=1)[0]
    return result["label"], result["score"]
