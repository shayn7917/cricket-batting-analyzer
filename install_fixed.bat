@echo off
echo ============================================
echo    CRICKET ANALYZER - SIMPLE INSTALL
echo ============================================
echo.

echo Step 1: Installing Python packages...
echo This may take a few minutes...
echo.

REM Install using wheel files to avoid building
pip install --upgrade pip
pip install streamlit==1.28.0
pip install opencv-python-headless==4.8.1.78
pip install numpy==1.24.3
pip install pillow==10.1.0

echo.
echo Step 2: Testing installation...
python -c "import cv2; print('✅ OpenCV installed')"
python -c "import streamlit; print('✅ Streamlit installed')"

echo.
echo ============================================
echo    INSTALLATION COMPLETE!
echo ============================================
echo.
echo To run the app: double-click run_app.bat
echo.
pause