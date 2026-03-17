import pdfplumber


def extract_from_pdf(path):

    data = {}

    with pdfplumber.open(path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()

    # simple extraction example
    # you can improve this later
    for line in text.split("\n"):

        if "Blood Pressure" in line:
            data["bp"] = float(line.split()[-1])

        if "Hemoglobin" in line:
            data["hemo"] = float(line.split()[-1])

    return data