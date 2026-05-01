import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
import os

# --- ADVANCED ARCHITECTURE: ATTENTION BLOCK ---
def attention_block(x):
    # This helps the AI focus on signal patterns and ignore random jamming
    avg_pool = layers.GlobalAveragePooling1D()(x)
    avg_pool = layers.Reshape((1, x.shape[-1]))(avg_pool)
    weights = layers.Dense(x.shape[-1], activation='sigmoid')(avg_pool)
    return layers.Multiply()([x, weights])

# --- DATA GENERATION ---
def create_dataset(num_samples=5000, length=1024):
    x_clean, x_noisy = [], []
    t = np.linspace(0, 1, length)
    print("--- Generating 5000 Synthetic Battlefield Signals ---")
    for _ in range(num_samples):
        freq = np.random.randint(10, 100)
        clean = np.sin(2 * np.pi * freq * t)
        noise = np.random.normal(0, 0.5, length)
        jammer = 1.0 * np.sin(2 * np.pi * np.random.randint(200, 1000) * t)
        noisy = clean + noise + jammer
        x_clean.append(clean)
        x_noisy.append(noisy)
    return np.array(x_noisy).reshape(-1, 1024, 1), np.array(x_clean).reshape(-1, 1024, 1)

# --- MODEL BUILDING ---
def build_defense_model():
    input_sig = layers.Input(shape=(1024, 1))
    
    # Encoder with Attention
    x = layers.Conv1D(64, 7, activation='relu', padding='same')(input_sig)
    x = attention_block(x) 
    x = layers.MaxPooling1D(2, padding='same')(x)
    
    x = layers.Conv1D(32, 3, activation='relu', padding='same')(x)
    encoded = layers.MaxPooling1D(2, padding='same')(x)

    # Decoder
    x = layers.Conv1D(32, 3, activation='relu', padding='same')(encoded)
    x = layers.UpSampling1D(2)(x)
    x = layers.Conv1D(64, 7, activation='relu', padding='same')(x)
    x = layers.UpSampling1D(2)(x)
    decoded = layers.Conv1D(1, 3, activation='linear', padding='same')(x)

    model = models.Model(input_sig, decoded)
    model.compile(optimizer='adam', loss='mse')
    return model

# --- EXECUTION ---
if __name__ == "__main__":
    X, Y = create_dataset()
    model = build_defense_model()
    print("--- Training Sector7 Defense Brain ---")
    model.fit(X, Y, epochs=10, batch_size=32, validation_split=0.2)
    model.save('sector7_signal_recovery.h5')
    print("--- SUCCESS: sector7_signal_recovery.h5 saved ---")