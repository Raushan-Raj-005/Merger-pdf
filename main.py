import pypdf
merger = pypdf.PdfWriter()

# from pypdf import PdfWriter
# merger = PdfWriter()

pdfs= ["Rajdemo.pdf","Demo.pdf","Merged.pdf"]
for pdf in pdfs:
    merger.append(pdf)
    
merger.write("Merged1.pdf")    

print("Mergeing Successfully Done")