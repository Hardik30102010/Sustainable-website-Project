
import os
import json
import subprocess
import tensorflow as tf

REPOSITORY = "Sustainable-website-Project"
USERNAME = "Hardik30102010"

DATASET_PATH = "Project/dataset"

CATEGORIES = [
    "cardboard",
    "e_waste",
    "glass",
    "metal",
    "organic",
    "paper",
    "plastic",
    "textile"
]

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 10

if not os.path.exists(REPOSITORY):
    subprocess.run([
        "git", "clone",
        "--depth", "1",
        f"https://github.com/{USERNAME}/{REPOSITORY}.git"
    ], check=True)

DATASET_PATH = os.path.join(
    REPOSITORY,
    DATASET_PATH
)

for category in CATEGORIES:
    folder = os.path.join(DATASET_PATH, category)

    if not os.path.isdir(folder):
        raise FileNotFoundError(
            f"Missing category: {category}"
        )

    count = len([
        f for f in os.listdir(folder)
        if f.lower().endswith(
            (".jpg", ".jpeg", ".png", ".bmp")
        )
    ])

    if count < 10:
        raise ValueError(
            f"Not enough images in {category}"
        )

train_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_names=CATEGORIES
)

validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_names=CATEGORIES
)

with open("classes.json", "w") as file:
    json.dump(CATEGORIES, file, indent=4)

train_data = train_data.prefetch(tf.data.AUTOTUNE)
validation_data = validation_data.prefetch(tf.data.AUTOTUNE)

model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(224, 224, 3)),
    tf.keras.layers.Rescaling(1./255),
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.1),

    tf.keras.layers.Conv2D(32, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Conv2D(64, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Conv2D(128, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(8, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS
)

model.evaluate(validation_data)

model.save("waste_model.keras")

print("Training completed!")

