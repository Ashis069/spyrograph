
# 🌈 Rainbow Spirograph Animator

A  **Streamlit** application that generates and animates mathematical curves (Hypotrochoids) with vibrant rainbow effects. Customize the geometry, watch it draw in real-time, and download your creation as a GIF.

## ✨ Features

* **Real-time Animation:** Watch the geometry unfold point-by-point.
* **Mathematical Precision:** Adjust the Large Circle (R), Small Circle (r), and Pen Distance (d) to create infinite variations.
* **GIF Export:** Save your animations directly to your device.


## 📐 The Mathematics

The curves are generated using the parametric equations for a **Hypotrochoid**:

$$x(\theta) = (R - r) \cos(\theta) + d \cos\left(\frac{R - r}{r} \theta\right)$$

$$y(\theta) = (R - r) \sin(\theta) - d \sin\left(\frac{R - r}{r} \theta\right)$$


## 🚀 Getting Started

### Prerequisites

You will need Python installed along with the following libraries:

```bash
pip install streamlit numpy matplotlib imageio

```

### Running the App

1. Save the code as `app.py`.
2. Run the following command in your terminal:

```bash
streamlit run app.py

```
![Spirograph Animation Loop](/demo/demo.gif)
![Spirograph Animation Loop](/demo/demo1.gif)
---
 



