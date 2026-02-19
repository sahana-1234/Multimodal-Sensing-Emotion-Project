from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)

text = "I am happy today"

result = emotion_classifier(text)

print("\n🔍 RAW OUTPUT FROM MODEL:")
print(result)
print("\nTYPE:", type(result))
