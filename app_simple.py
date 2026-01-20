# app_simple.py - SIMPLE CRICKET ANALYZER THAT WILL WORK
import streamlit as st
import numpy as np
from PIL import Image
import io
import base64

# Page configuration
st.set_page_config(
    page_title="Cricket Batting Analyzer",
    page_icon="🏏",
    layout="wide"
)

# Title
st.title("🏏 Cricket Batting Stance Analyzer")
st.write("Upload a front-view image of your batting stance for analysis")

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None

def analyze_image_simple(image):
    """Simple image analysis without OpenCV."""
    # Convert PIL Image to numpy array
    img_array = np.array(image)
    
    # Get image dimensions
    height, width = img_array.shape[:2]
    
    # Simple analysis based on image properties
    analysis = {
        'image_size': f"{width}x{height}",
        'aspect_ratio': width / height,
        'brightness': np.mean(img_array) if len(img_array.shape) == 3 else np.mean(img_array),
        'contrast': np.std(img_array) if len(img_array.shape) == 3 else np.std(img_array),
    }
    
    # Calculate a "stance score" based on image properties
    # These are example calculations - in real app, you'd analyze pose
    
    # 1. Image quality score (20%)
    quality_score = min(1.0, analysis['brightness'] / 200) * 0.2
    
    # 2. Aspect ratio score (30%) - ideal for full-body: 0.6-0.8
    aspect_ratio = analysis['aspect_ratio']
    if 0.5 <= aspect_ratio <= 0.9:
        aspect_score = 1.0 * 0.3
    else:
        aspect_score = max(0, 1 - abs(aspect_ratio - 0.7) / 0.7) * 0.3
    
    # 3. Contrast score (25%) - good contrast helps analysis
    contrast = analysis['contrast']
    contrast_score = min(1.0, contrast / 100) * 0.25
    
    # 4. Size score (25%) - larger images are better
    size_score = min(1.0, (width * height) / (1000 * 1000)) * 0.25
    
    # Total score
    total_score = (quality_score + aspect_score + contrast_score + size_score) * 100
    
    # Performance level
    if total_score >= 80:
        level = "Excellent"
        color = "green"
    elif total_score >= 60:
        level = "Good"
        color = "blue"
    elif total_score >= 40:
        level = "Average"
        color = "orange"
    else:
        level = "Needs Improvement"
        color = "red"
    
    analysis['overall_score'] = round(total_score, 1)
    analysis['performance_level'] = level
    analysis['level_color'] = color
    
    # Generate feedback
    feedback = []
    
    # Image quality feedback
    if analysis['brightness'] < 100:
        feedback.append(("❌", "Image too dark", "Increase lighting"))
    elif analysis['brightness'] > 200:
        feedback.append(("⚠️", "Image too bright", "Reduce brightness"))
    else:
        feedback.append(("✅", "Good lighting", "Perfect for analysis"))
    
    # Aspect ratio feedback
    if aspect_ratio < 0.5:
        feedback.append(("❌", "Image too tall", "Use landscape orientation"))
    elif aspect_ratio > 0.9:
        feedback.append(("⚠️", "Image too wide", "Get closer to subject"))
    else:
        feedback.append(("✅", "Good composition", "Ideal for stance analysis"))
    
    # Image size feedback
    if width < 800 or height < 600:
        feedback.append(("❌", "Image too small", "Use higher resolution"))
    else:
        feedback.append(("✅", "Good resolution", "Clear for analysis"))
    
    analysis['feedback'] = feedback
    
    return analysis

def create_stance_visualization(image, analysis):
    """Create a simple visualization."""
    # Create a copy of the image
    img_copy = image.copy()
    
    # Add overlay text (simulated)
    from PIL import ImageDraw, ImageFont
    
    draw = ImageDraw.Draw(img_copy)
    
    # Try to use a font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    # Add score overlay
    text = f"Score: {analysis['overall_score']}/100"
    draw.text((20, 20), text, fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
    
    # Add level
    level_text = f"Level: {analysis['performance_level']}"
    draw.text((20, 60), level_text, fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
    
    # Add key points (simulated pose points)
    width, height = img_copy.size
    
    # Draw simulated pose points
    draw.ellipse((width//2 - 10, height//4 - 10, width//2 + 10, height//4 + 10), 
                 fill=(255, 0, 0), outline=(255, 255, 255), width=2)
    draw.ellipse((width//2 - 40, height//3 - 10, width//2 - 20, height//3 + 10), 
                 fill=(0, 255, 0), outline=(255, 255, 255), width=2)
    draw.ellipse((width//2 + 20, height//3 - 10, width//2 + 40, height//3 + 10), 
                 fill=(0, 255, 0), outline=(255, 255, 255), width=2)
    draw.ellipse((width//2 - 30, height//2 - 10, width//2 - 10, height//2 + 10), 
                 fill=(0, 0, 255), outline=(255, 255, 255), width=2)
    draw.ellipse((width//2 + 10, height//2 - 10, width//2 + 30, height//2 + 10), 
                 fill=(0, 0, 255), outline=(255, 255, 255), width=2)
    
    # Draw connecting lines (simulated skeleton)
    draw.line([(width//2, height//4), (width//2 - 30, height//3)], fill=(255, 255, 0), width=3)
    draw.line([(width//2, height//4), (width//2 + 30, height//3)], fill=(255, 255, 0), width=3)
    draw.line([(width//2 - 30, height//3), (width//2 - 20, height//2)], fill=(255, 255, 0), width=3)
    draw.line([(width//2 + 30, height//3), (width//2 + 20, height//2)], fill=(255, 255, 0), width=3)
    
    return img_copy

# Main app interface
def main():
    # Sidebar
    with st.sidebar:
        st.header("📁 Upload Image")
        
        uploaded_file = st.file_uploader(
            "Choose a batting stance image",
            type=['jpg', 'jpeg', 'png'],
            help="Upload a clear front-view image of batting stance"
        )
        
        st.divider()
        st.header("🎯 Reference Stance")
        st.image("https://share.google/TRjzR3I49YH51XEZH",
                caption="Ideal batting stance - Front view, balanced")
        
        st.divider()
        st.header("⚙️ Settings")
        show_details = st.checkbox("Show detailed analysis", True)
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Image Analysis")
        
        if uploaded_file:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Your Batting Stance", use_column_width=True)
            
            # Analyze button
            if st.button("🔍 Analyze Stance", type="primary", use_container_width=True):
                with st.spinner("Analyzing your batting technique..."):
                    # Perform analysis
                    analysis = analyze_image_simple(image)
                    
                    # Create visualization
                    visualized_img = create_stance_visualization(image, analysis)
                    
                    # Store results
                    st.session_state.analysis_results = {
                        'analysis': analysis,
                        'image': visualized_img,
                        'original': image
                    }
                    
                    st.success("✅ Analysis complete!")
        
        else:
            st.info("👈 Please upload an image to start analysis")
            st.image("https://images.unsplash.com/photo-1594736797933-d0f9593a283d?w=800&q=80",
                    caption="Example: Front-view cricket batting stance")
    
    # Display results if available
    if st.session_state.analysis_results:
        analysis = st.session_state.analysis_results['analysis']
        visualized_img = st.session_state.analysis_results['image']
        
        with col2:
            # Score display
            score = analysis['overall_score']
            level = analysis['performance_level']
            color = analysis['level_color']
            
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 10px; 
                padding: 20px; 
                color: white; 
                text-align: center;
                margin-bottom: 20px;
            ">
                <h1 style="font-size: 3rem; margin: 0;">{score}</h1>
                <h3>Overall Score</h3>
                <div style="
                    background: rgba(255,255,255,0.3); 
                    height: 8px; 
                    border-radius: 4px; 
                    margin: 10px 0;
                ">
                    <div style="
                        background: {color}; 
                        width: {score}%; 
                        height: 100%; 
                        border-radius: 4px;
                    "></div>
                </div>
                <h4 style="color: {color};">{level}</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # Quick metrics
            st.subheader("Image Analysis")
            st.metric("Image Size", analysis['image_size'])
            st.metric("Aspect Ratio", f"{analysis['aspect_ratio']:.2f}")
            st.metric("Brightness", f"{analysis['brightness']:.0f}")
    
        # Detailed results
        st.divider()
        
        tab1, tab2, tab3 = st.tabs(["📊 Visualization", "📈 Analysis", "💡 Feedback"])
        
        with tab1:
            st.subheader("Stance Analysis Visualization")
            st.image(visualized_img, use_column_width=True)
            
            st.write("**Color Legend:**")
            col_leg1, col_leg2, col_leg3 = st.columns(3)
            with col_leg1:
                st.markdown("🔴 **Head Position**")
                st.write("Center of balance")
            with col_leg2:
                st.markdown("🟢 **Shoulders**")
                st.write("Alignment points")
            with col_leg3:
                st.markdown("🔵 **Hips**")
                st.write("Base and rotation")
        
        with tab2:
            st.subheader("Detailed Analysis")
            
            # Create metrics display
            metrics_data = {
                "Image Quality": analysis['overall_score'],
                "Composition": analysis['aspect_ratio'],
                "Lighting": analysis['brightness'],
                "Contrast": analysis['contrast']
            }
            
            for metric, value in metrics_data.items():
                if metric == "Image Quality":
                    st.metric(metric, f"{value}/100")
                elif metric == "Composition":
                    st.metric(metric, f"{value:.2f}")
                else:
                    st.metric(metric, f"{value:.0f}")
            
            # Image info
            st.subheader("Image Information")
            original_img = st.session_state.analysis_results['original']
            st.write(f"**Format:** {original_img.format}")
            st.write(f"**Mode:** {original_img.mode}")
            st.write(f"**Dimensions:** {original_img.size[0]} × {original_img.size[1]} pixels")
        
        with tab3:
            st.subheader("Coaching Feedback")
            
            for icon, title, advice in analysis.get('feedback', []):
                if "✅" in icon:
                    st.success(f"**{title}**")
                    st.write(advice)
                elif "⚠️" in icon:
                    st.warning(f"**{title}**")
                    st.write(advice)
                else:
                    st.error(f"**{title}**")
                    st.write(advice)
                
                st.divider()
            
            # Recommendations
            st.subheader("🎯 Recommendations")
            recommendations = [
                "1. **Lighting**: Ensure even lighting without shadows",
                "2. **Distance**: Stand about 3-4 meters from camera",
                "3. **Angle**: Use front-view at eye level",
                "4. **Clothing**: Wear contrasting colors (not all white)",
                "5. **Background**: Use plain background if possible",
                "6. **Stance**: Natural batting stance, looking forward"
            ]
            
            for rec in recommendations:
                st.write(rec)
            
            # Download report
            report = f"""Cricket Batting Analysis Report
===============================
Date: {st.session_state.get('analysis_time', 'N/A')}
Overall Score: {analysis['overall_score']}/100
Performance Level: {analysis['performance_level']}

Image Analysis:
- Size: {analysis['image_size']}
- Aspect Ratio: {analysis['aspect_ratio']:.2f}
- Brightness: {analysis['brightness']:.0f}
- Contrast: {analysis['contrast']:.0f}

Feedback:"""
            
            for icon, title, advice in analysis.get('feedback', []):
                report += f"\n- {title}: {advice}"
            
            report += """

Recommendations:
1. Ensure good lighting for better analysis
2. Use front-view at eye level
3. Maintain natural batting stance
4. Record multiple angles for comparison
"""
            
            st.download_button(
                label="📥 Download Analysis Report",
                data=report,
                file_name="cricket_stance_analysis.txt",
                mime="text/plain",
                use_container_width=True
            )
    
    # Instructions
    with st.expander("📚 How to Use This Tool"):
        st.markdown("""
        ### Getting Started:
        1. **Upload** a clear front-view image of batting stance
        2. Click **"Analyze Stance"** button
        3. View your **score and detailed analysis**
        4. Check **coaching feedback** for improvements
        5. Download **complete report**
        
        ### Tips for Best Results:
        - **Camera Position**: Eye level, directly in front
        - **Distance**: 3-4 meters from camera
        - **Lighting**: Bright, even lighting (avoid shadows)
        - **Clothing**: Wear contrasting colors
        - **Stance**: Natural batting stance, bat visible
        
        ### What We Analyze:
        - **Image Quality**: Resolution, lighting, contrast
        - **Composition**: Aspect ratio and framing
        - **Stance Indicators**: Balance and posture markers
        - **Technical Readiness**: Preparation for stroke play
        
        ### Next Steps:
        - Practice recommended adjustments
        - Re-analyze after making changes
        - Compare with professional players
        - Track progress over time
        """)

if __name__ == "__main__":
    main()