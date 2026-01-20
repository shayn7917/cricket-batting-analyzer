# test_install.py
print("Testing Python installation...")

try:
    import streamlit as st
    print(f"✅ Streamlit: {st.__version__}")
except:
    print("❌ Streamlit not installed")

try:
    import numpy as np
    print(f"✅ NumPy: {np.__version__}")
except:
    print("❌ NumPy not installed")

try:
    from PIL import Image
    print("✅ PIL/Pillow installed")
except:
    print("❌ PIL not installed")

print("\n✅ If you see all checks, installation was successful!")
print("Run the app with: streamlit run app_simple.py")