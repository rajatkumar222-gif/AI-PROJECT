from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()

    # Define Theme Colors
    DARK_BG = RGBColor(10, 10, 20) # Very Dark Blue
    CYAN_TEXT = RGBColor(0, 255, 255) # Cyan
    WHITE_TEXT = RGBColor(255, 255, 255) # White

    def set_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BG

    def add_slide_title(slide, text):
        title = slide.shapes.title
        title.text = text
        title_text_frame = title.text_frame
        p = title_text_frame.paragraphs[0]
        p.font.bold = True
        p.font.size = Pt(44)
        p.font.color.rgb = CYAN_TEXT
        p.alignment = PP_ALIGN.LEFT

    def add_content(slide, text_list):
        left = Inches(0.5)
        top = Inches(1.5)
        width = Inches(9)
        height = Inches(5)
        
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True
        
        for item in text_list:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(24)
            p.font.color.rgb = WHITE_TEXT
            p.space_after = Pt(10)

    # --- Slide 1: Title ---
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_background(slide)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Jarvis: AI Gesture Control"
    title.text_frame.paragraphs[0].font.color.rgb = CYAN_TEXT
    title.text_frame.paragraphs[0].font.size = Pt(60)
    
    subtitle.text = "AI-Driven Touchless Computer Interaction System\nRefining the Future of HCI"
    subtitle.text_frame.paragraphs[0].font.color.rgb = WHITE_TEXT
    subtitle.text_frame.paragraphs[0].font.size = Pt(32)

    # --- Slide 2: Abstract ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "Abstract")
    add_content(slide, [
        "A system that translates real-time hand movements into mouse actions.",
        "Uses computer vision for seamless control.",
        "Provides a touchless experience using standard webcams.",
        "Eliminates the need for traditional input devices in specific contexts."
    ])

    # --- Slide 3: Problem Statement ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "Problem Statement")
    add_content(slide, [
        "Traditional devices require physical contact and desk space.",
        "Limited accessibility for users with physical disabilities.",
        "Hygiene concerns in public or medical environments.",
        "Inefficiency during presentations or multi-tasking."
    ])

    # --- Slide 4: Technology Stack ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "Technology Stack")
    add_content(slide, [
        "Python 3.x: Core programming logic.",
        "MediaPipe: 21-point skeletal hand tracking.",
        "OpenCV: Real-time image & video processing.",
        "PyAutoGUI: Desktop automation and control.",
        "NumPy: Precise coordinate mapping and interpolation."
    ])

    # --- Slide 5: System Architecture ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "System Architecture")
    add_content(slide, [
        "Frame Acquisition: Real-time video mirroring.",
        "Hand Landmark Detection: Extracting X, Y coordinates of 21 points.",
        "Coordinate Interpolation: Mapping camera resolution to screen resolution.",
        "Smoothing Algorithm: Exponential Moving Average (EMA) for jitter reduction.",
        "Gesture Engine: Logic for Move, Click, and Drag & Drop."
    ])

    # --- Slide 6: Key Features ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "Key Features")
    add_content(slide, [
        "Real-time & Low Latency: Optimized for consumer hardware.",
        "Interactive HUD: Visual feedback with skeletal overlay.",
        "High Precision: Smoothened movement for granular tasks.",
        "User Friendly: Intuitive gestures mimicking natural touch."
    ])

    # --- Slide 7: Future Scope ---
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    set_background(slide)
    add_slide_title(slide, "Future Scope")
    add_content(slide, [
        "Multi-Hand Interaction: Zooming/Rotating controls.",
        "Custom Gesture Library: Mapping signs to keyboard shortcuts.",
        "Face/Voice Integration: A full multimodal AI assistant.",
        "AR Integration: Controlling holographic interfaces."
    ])

    prs.save("Jarvis_Synopsis.pptx")
    print("PowerPoint Generated: Jarvis_Synopsis.pptx")

if __name__ == "__main__":
    create_presentation()
