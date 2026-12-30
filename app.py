from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

MODEL_PATH = Path(__file__).parent / "model.keras"
CLASS_NAMES = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot",
]


@st.cache_resource
def load_model():
    import tensorflow as tf
    return tf.keras.models.load_model(MODEL_PATH)


def prepare(img, invert):
    img = ImageOps.exif_transpose(img).convert("L")
    if invert:
        img = ImageOps.invert(img)
    img = ImageOps.pad(img, (28, 28), color=0)
    return np.array(img, dtype="float32").reshape(1, 28, 28, 1) / 255


st.title("Clothing Classifier")
if not MODEL_PATH.exists():
    st.error("model.keras tidak ada")
    st.stop()

file = st.file_uploader("upload gambar pakaian anda", type=["png", "jpg", "jpeg"])
invert = st.checkbox("image has a light background", value=True)

if file:
    img = Image.open(file)
    st.image(img, width=200)

    probs = load_model().predict(prepare(img, invert), verbose=0)[0]
    best = int(np.argmax(probs))
    st.success(f"{CLASS_NAMES[best]} ({probs[best]:.1%})")
    st.bar_chart(dict(zip(CLASS_NAMES, probs.tolist())))
