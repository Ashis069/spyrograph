import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import imageio
import io
from matplotlib.collections import LineCollection

# --- Page (Dark Mode) ---
st.set_page_config(page_title="Rainbow Spirograph", layout="centered")



st.title("🌈 Rainbow Spirograph Animator")

# --- Sidebar Controls ---
st.sidebar.header("Settings")
R = st.sidebar.slider("Large Circle (R)", 5.0, 20.0, 15.0)
r = st.sidebar.slider("Small Circle (r)", 1.0, 10.0, 5.2)
d = st.sidebar.slider("Pen Distance (d)", 1.0, 10.0, 7.0)
p = st.sidebar.slider("Number of Points ", 1000, 100000, 10000)
color_mode = st.sidebar.selectbox("Color Theme", ["🌈 Rainbow", "🔴 Red", "🟢 Green", "🔵 Blue", "🟡 Yellow", "🟣 Purple"])
actual_color = color_mode.split(" ")[1].lower()

# --- Calculation ---
t = np.linspace(0, 50, p)
x = (R - r) * np.cos(t) + d * np.cos((R - r) / r * t)
y = (R - r) * np.sin(t) - d * np.sin((R - r) / r * t)

# --- Animation & Recording Logic ---
placeholder = st.empty()
frames = [] # To store frames for GIF

if st.button("Generate & Animate"):
    # Progress bar for GIF processing
    progress_bar = st.progress(0)
    
    for i in range(10, len(t), 20):
        # Black Background
        fig, ax = plt.subplots(figsize=(6, 6), facecolor='black')
        ax.set_facecolor('black')
        
        points = np.array([x[:i], y[:i]]).T.reshape(-1, 1, 2)
        segments = np.concatenate([points[:-1], points[1:]], axis=1)
        # rainbow effect
        if actual_color == "rainbow":

            lc = LineCollection(segments, cmap='hsv', linewidth=1.5)
            lc.set_array(np.linspace(0, 1, len(segments))) # Map colors to segments
            ax.add_collection(lc)
            
        else:
            ax.plot(x[:i], y[:i], color=actual_color, lw=1)
        
        # Formatting
        limit = R + d + 2
        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.axis('off')
        
        # Display in Streamlit
        placeholder.pyplot(fig)
        
        # --- Save Frame for GIF ---
        buf = io.BytesIO()
        fig.savefig(buf, format='png', facecolor=fig.get_facecolor())
        buf.seek(0)
        frames.append(imageio.v2.imread(buf))
        
        plt.close(fig)
        progress_bar.progress(i / len(t))

    # --- Create GIF Download ---
    st.success("Animation Complete!")
    
    gif_buf = io.BytesIO()
    imageio.v2.mimsave(gif_buf, frames, format='GIF', fps=15)
    
    st.download_button(
        label=" 💾 Download as GIF",
        data=gif_buf.getvalue(),
        file_name="spirograph.gif",
        mime="image/gif"
    )

else:
    st.info("Adjust settings and click 'Generate' to see the animation.")