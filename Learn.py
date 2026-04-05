import easyocr

# Create an OCR reader object
reader = easyocr.Reader(['en'])

# Read text from an image

# result = reader.readtext('Hindi Job.webp')

result = reader.readtext('Sales.jpg')

# result = reader.readtext('Dentist.jpg')

# result = reader.readtext('Sales.jpg')

# result = reader.readtext('Topics.png')

result = reader.readtext('Rudra.png')

# Print the extracted text
for detection in result:
    print(detection[1])


