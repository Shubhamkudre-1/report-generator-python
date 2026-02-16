import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Load CSV
data = pd.read_csv("data.csv")

# Create PDF
pdf = canvas.Canvas("output.pdf", pagesize=letter)
width, height = letter

y = height - 50

pdf.setFont("Helvetica", 12)

pdf.drawString(50, y, "Student Report")
y -= 30

for index, row in data.iterrows():
    line = f"{row['Name']} | Score: {row['Score']} | Grade: {row['Grade']}"
    pdf.drawString(50, y, line)
    y -= 20

pdf.save()

print("PDF Generated Successfully!")