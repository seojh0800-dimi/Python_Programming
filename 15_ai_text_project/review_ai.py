# AI 모듈
# - 파인 튜닝한 모델로 급식 리뷰를 긍정 / 부정으로 분류

import os
import spaces
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")


classifier = pipeline("text-classification", model=MODEL_DIR, device = "cuda")

@spaces.GPU
def classify(text):
    result = classifier()(text)[0]
    return result["label"], result["score"]      # 예) ("긍정", 0.81)
