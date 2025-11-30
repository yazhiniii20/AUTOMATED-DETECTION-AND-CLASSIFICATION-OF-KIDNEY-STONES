from fpdf import FPDF
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'KidneyAI - Diagnostic Report', 0, 1, 'C')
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
        pdf.cell(0, 6, f"Stone Type: {scan_data.stone_type}", 0, 1)
        pdf.cell(0, 6, f"Size: {scan_data.stone_size}", 0, 1)
        pdf.cell(0, 6, f"Location: {scan_data.stone_location}", 0, 1)
        pdf.cell(0, 6, f"Severity: {scan_data.severity}", 0, 1)
        pdf.cell(0, 6, f"Recurrence Risk: {scan_data.risk_score*100:.0f}%", 0, 1)
        
        pdf.ln(5)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 10, 'Recommendations:', 0, 1)
        pdf.set_font('Arial', '', 10)
        
        if scan_data.stone_type == "Calcium Oxalate":
            pdf.multi_cell(0, 6, "- Increase fluid intake.\n- Reduce sodium.\n- Limit oxalate-rich foods (spinach, nuts).")
        elif scan_data.stone_type == "Uric Acid":
            pdf.multi_cell(0, 6, "- Limit animal protein.\n- Lose weight if overweight.")
        else:
            pdf.multi_cell(0, 6, "- Consult a specialist for specific treatment.")
            
    pdf.ln(10)
    
    # Images
    if os.path.exists(scan_data.image_path):
        pdf.image(scan_data.image_path, x=10, w=90)
        pdf.cell(0, 10, "Original Scan", 0, 1)
        
    if scan_data.heatmap_path and os.path.exists(scan_data.heatmap_path):
        pdf.image(scan_data.heatmap_path, x=110, y=pdf.get_y()-10, w=90) # Rough positioning
        
    pdf.output(output_path)
