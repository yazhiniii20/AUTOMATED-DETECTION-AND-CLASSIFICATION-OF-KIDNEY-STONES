from fpdf import FPDF
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'KidneySense - Diagnostic Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_report(scan_data, user_data, output_path):
    pdf = PDFReport()
    pdf.add_page()
    
    # Patient Info
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Patient Information', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f"Name: {user_data.full_name}", 0, 1)
    pdf.cell(0, 6, f"Email: {user_data.email}", 0, 1)
    pdf.cell(0, 6, f"Age: {user_data.age}", 0, 1)
    pdf.cell(0, 6, f"Date: {scan_data.upload_date.strftime('%Y-%m-%d')}", 0, 1)
    pdf.ln(10)
    
    # Diagnosis
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Diagnostic Results', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    status = "Positive" if scan_data.stone_present == "Present" else "Negative"
    pdf.cell(0, 6, f"Status: {status}", 0, 1)
    pdf.cell(0, 6, f"Confidence: {scan_data.confidence_score*100:.1f}%", 0, 1)
    
    if scan_data.stone_present == "Present":
        pdf.cell(0, 6, f"Diagnosis: {scan_data.stone_type}", 0, 1) # Using stone_type field for diagnosis
        pdf.cell(0, 6, f"Size: {scan_data.stone_size}", 0, 1)
        pdf.cell(0, 6, f"Location: {scan_data.stone_location}", 0, 1)
        pdf.cell(0, 6, f"Severity: {scan_data.severity}", 0, 1)
        pdf.cell(0, 6, f"Recurrence Risk: {scan_data.risk_score*100:.0f}%", 0, 1)
        
        pdf.ln(5)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 10, 'Recommendations:', 0, 1)
        pdf.set_font('Arial', '', 10)
        
        from .recommendations import get_recommendations
        recommendations = get_recommendations(scan_data.stone_type)
        
        for rec in recommendations:
             pdf.multi_cell(0, 6, f"- {rec}")
    else:
        pdf.cell(0, 6, "Diagnosis: Normal", 0, 1)
        pdf.ln(5)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 10, 'Recommendations:', 0, 1)
        pdf.set_font('Arial', '', 10)
        pdf.multi_cell(0, 6, "- Maintain a healthy lifestyle.\n- Stay hydrated.")
            
    pdf.ln(10)
    
    # Images
    try:
        if os.path.exists(scan_data.image_path):
            abs_image_path = os.path.abspath(scan_data.image_path)
            pdf.image(abs_image_path, x=10, w=60)
            pdf.text(10, pdf.get_y() + 5, "Original Scan")
    except Exception as e:
        print(f"Error adding original image to PDF: {e}")
        
    try:
        if scan_data.heatmap_path and os.path.exists(scan_data.heatmap_path):
            abs_heatmap_path = os.path.abspath(scan_data.heatmap_path)
            pdf.image(abs_heatmap_path, x=80, y=pdf.get_y()-60, w=60) # Adjust positioning
            pdf.text(80, pdf.get_y() + 5, "Heatmap")
    except Exception as e:
        print(f"Error adding heatmap to PDF: {e}")

    # Segmentation Image
    try:
        segmentation_path = f"{scan_data.image_path}_segmentation.png"
        if os.path.exists(segmentation_path):
            abs_seg_path = os.path.abspath(segmentation_path)
            pdf.image(abs_seg_path, x=150, y=pdf.get_y()-60, w=60)
            pdf.text(150, pdf.get_y() + 5, "Detected Area")
    except Exception as e:
        print(f"Error adding segmentation image to PDF: {e}")
        
    pdf.output(output_path)
