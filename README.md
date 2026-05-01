# 🛡️ Adversarial Signal Reconstruction for Secure Defense Communications

### **Project Overview**
This project, developed for the **TE AI & DS** curriculum, implements a **Neural Signal Sanitizer** designed for Electronic Counter-Countermeasures (ECCM). It uses a **Convolutional Autoencoder with Attention** to reconstruct friendly voice signals compromised by high-power adversarial jamming in real-time.

### **📂 Project Structure**
* **`app.py`**: Tactical Dashboard (Streamlit Web Interface).
* **`defense_ai.py`**: Model training script with Attention-Gated architecture.
* **`sector7_signal_recovery.h5`**: The pre-trained Neural Network "Brain".
* **`main_control.py`**: Central execution hub for the system.
* **`requirements.txt`**: List of Python dependencies.

### **🚀 How to Run**
1.  **Install Dependencies**:
    Open your terminal in this folder and run:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Training (Optional)**:
    If you wish to re-train the brain, run:
    ```bash
    python defense_ai.py
    ```
3.  **Launch Dashboard**:
    To start the live defense interface, run:
    ```bash
    streamlit run app.py
    ```

### **🛠️ Technical Specifications**
* **Architecture**: 1D Convolutional layers + Global Average Pooling Attention.
* **Input**: 1024-sample raw audio buffer (8000Hz).
* **Explainable AI**: Real-time **SNR Gain (dB)** tracking and **Voice Activity Detection (VAD)** light.