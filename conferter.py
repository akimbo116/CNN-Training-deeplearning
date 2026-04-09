import tensorflowjs as tfjs
from tensorflow import keras

model = keras.models.load_model("phishing_model.keras")
tfjs.converters.save_keras_model(model, "tfjs_model_python")
