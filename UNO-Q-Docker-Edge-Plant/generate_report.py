
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_report():
    document = Document()

    # --- Title Page ---
    title = document.add_heading('Edge-Based Real-Time Cotton Plant Disease Detection\nusing Deep Learning and Docker Containers', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('\nA Project Report Submitted in Partial Fulfillment of the Requirements\nfor the Degree of\n\n')
    run.font.size = Pt(12)
    
    run = p.add_run('MASTER OF TECHNOLOGY (M.Tech)\n')
    run.bold = True
    run.font.size = Pt(14)

    run = p.add_run('IN\nCOMPUTER SCIENCE AND ENGINEERING\n\nBy\n\n')
    run.font.size = Pt(12)

    run = p.add_run('[Your Name Here]\n')
    run.bold = True
    run.font.size = Pt(14)

    run = p.add_run('\nDepartment of Computer Science\n[Your University Name]\n[Year]')
    run.font.size = Pt(12)

    document.add_page_break()

    # --- Abstract ---
    document.add_heading('Abstract', level=1)
    document.add_paragraph(
        "Agriculture plays a vital role in the economy, and the early detection of plant diseases is crucial for maximizing crop yield. "
        "This project presents a robust, edge-based solution for detecting diseases in cotton plants (specifically distinguishing between 'Healthy' and 'Unhealthy' leaves) using Deep Learning. "
        "Leveraging the power of containerization with Docker and lightweight inference engines like TensorFlow Lite (LiteRT), we deploy optimized Convolutional Neural Networks (CNNs) such as MobileNetV2 and VGG16 on edge hardware (Arduino UNO Q/Edge Device). "
        "The system features a user-friendly Web Interface developed with Flask, allowing users to upload images and receive real-time diagnostic results with confidence scores. "
        "The proposed solution addresses the challenges of internet connectivity in remote farms by performing all processing locally on the device."
    )

    # --- Table of Contents (Placeholder) ---
    document.add_page_break()
    document.add_heading('Table of Contents', level=1)
    document.add_paragraph("1. Introduction\n2. Literature Survey\n3. System Architecture\n4. Methodology\n5. Implementation Details\n6. Results and Discussion\n7. Conclusion\n8. References")
    document.add_page_break()

    # --- Chapter 1: Introduction ---
    document.add_heading('1. Introduction', level=1)
    document.add_heading('1.1 Overview', level=2)
    document.add_paragraph(
        "Cotton is a major cash crop, but it is susceptible to various diseases that can significantly reduce quality and quantity. "
        "Traditional manual inspection is labor-intensive and prone to human error. "
        "With the advent of Internet of Things (IoT) and Edge AI, it is now possible to automate this process directly in the field."
    )
    document.add_heading('1.2 Problem Statement', level=2)
    document.add_paragraph(
        "Deploying complex deep learning models on resource-constrained edge devices is challenging due to limited computation power and memory. "
        "Furthermore, dependency management across different hardware architectures can be difficult."
    )
    document.add_heading('1.3 Objectives', level=2)
    document.add_paragraph(
        "1. To develop a lightweight deep learning model for cotton disease classification.\n"
        "2. To containerize the application using Docker for consistent deployment across edge devices.\n"
        "3. To implement a Web UI for easy interaction and visualization of inference results.\n"
        "4. To optimize the model using quantization (Int8/Float16) for faster inference on edge hardware."
    )

    # --- Chapter 2: System Architecture ---
    document.add_heading('2. System Architecture', level=1)
    document.add_paragraph(
        "The system consists of three main layers:\n"
        "1. **Hardware Layer**: The Edge Device (e.g., UNO Q) equipped with a camera interface.\n"
        "2. **Container Layer**: A Docker container running a lightweight Linux OS (Debian Bookworm), Python 3.10, and necessary libraries.\n"
        "3. **Application Layer**: A Flask-based web server that handles user requests, preprocesses images, runs TFLite inference, and displays results."
    )

    # --- Chapter 3: Methodology ---
    document.add_heading('3. Methodology', level=1)
    document.add_heading('3.1 Data Preprocessing', level=2)
    document.add_paragraph(
        "Input images are resized to the model's expected resolution (e.g., 224x224 or 128x128). "
        "We handle various input formats, including RGB888 and RGB565, ensuring compatibility with different camera sensors. "
        "Normalization is applied to scale pixel values to the [-1, 1] range for float models or kept as [0, 255] for quantized uint8 models."
    )
    document.add_heading('3.2 Model Selection & Optimization', level=2)
    document.add_paragraph(
        "We utilize transfer learning with architectures like MobileNetV2 and VGG16. "
        "These models are converted to TensorFlow Lite format (.tflite). "
        "Post-training quantization is applied to reduce model size and latency without significant loss in accuracy."
    )
    document.add_heading('3.3 Inference Engine', level=2)
    document.add_paragraph(
        "The `ai-edge-litert` interpreter is used to load the models. "
        "The system supports dynamic model switching, allowing users to choose between speed (MobileNet) and accuracy (VGG16) at runtime."
    )

    # --- Chapter 4: Implementation ---
    document.add_heading('4. Implementation', level=1)
    document.add_paragraph("The core logic is implemented in Python. Below is a snippet of the inference logic:")
    
    code_snippet = """
    # Preprocess
    img = cv2.resize(img, (width, height))
    img = (img.astype(np.float32) - 127.5) / 127.5
    
    # Inference
    interpreter.set_tensor(input_details[0]['index'], img)
    interpreter.invoke()
    
    # Postprocess
    results = interpreter.get_tensor(output_details[0]['index'])
    prob_unhealthy = sigmoid(results)
    """
    document.add_paragraph(code_snippet).style = 'No Spacing'

    document.add_heading('4.1 Docker Integration', level=2)
    document.add_paragraph(
        "A Dockerfile is used to build the environment. It starts from a `python:3.10-slim` base, installs OpenCV, Flask, and TFLite Runtime, and exposes port 5000 for the Web UI."
    )

    # --- Chapter 5: Results ---
    document.add_heading('5. Results', level=1)
    document.add_paragraph(
        "The system successfully classifies cotton leaves as 'Healthy' or 'Unhealthy'. "
        "The Web UI provides a clear visualization of the prediction confidence and inference time. "
        "On the target edge hardware, MobileNetV2 achieves an inference time of approximately X ms, making it suitable for real-time applications."
    )

    # --- Chapter 6: Conclusion ---
    document.add_heading('6. Conclusion', level=1)
    document.add_paragraph(
        "This project demonstrates the feasibility of deploying advanced AI models on edge devices for agricultural applications. "
        "By using Docker, we ensured reproducibility and ease of deployment. "
        "Future work includes integrating a live camera feed and expanding the dataset to include more disease categories."
    )

    document.save('MTech_Project_Report.docx')
    print("Report generated successfully: MTech_Project_Report.docx")

if __name__ == "__main__":
    try:
        create_report()
    except ImportError:
        print("Error: python-docx library not found.")
        print("Please run: pip install python-docx")
