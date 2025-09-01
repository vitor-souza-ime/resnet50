import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import requests
from PIL import Image
from io import BytesIO

# URL da imagem
url = "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Cat_November_2010-1a.jpg/800px-Cat_November_2010-1a.jpg"

# Cabeçalhos para evitar erro 403
headers = {"User-Agent": "Mozilla/5.0"}

# Baixar imagem
response = requests.get(url, headers=headers, stream=True)
response.raise_for_status()

# Abrir imagem em RGB e redimensionar
img = Image.open(BytesIO(response.content)).convert("RGB").resize((224, 224))

# Pré-processar imagem
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array = preprocess_input(img_array)

# Carregar modelo ResNet50
model = ResNet50(weights='imagenet')

# Fazer predição
preds = model.predict(img_array)
top_preds = decode_predictions(preds, top=3)[0]

# 🔹 Imprimir no console
print("📘 Previsão com ResNet50:")
for (_, name, prob) in top_preds:
    print(f"{name}: {prob*100:.2f}%")

# 🔹 Mostrar imagem com resumo no título
plt.imshow(img)
plt.axis('off')
plt.title("Top-1: " + f"{top_preds[0][1]} ({top_preds[0][2]*100:.2f}%)")
plt.show()
