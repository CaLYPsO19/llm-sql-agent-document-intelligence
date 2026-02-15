# from paddleocr import PaddleOCR

# # ocr = PaddleOCR(lang="en")
# ocr = PaddleOCR(
#     lang="en",
#     use_angle_cls=True,
#     # use_gpu=False,
#     enable_mkldnn=False   
# )


# def extract_text(image_path):
#     result = ocr.ocr(image_path)
#     text = " ".join([line[1][0] for page in result for line in page])
#     return """
#     INCOME TAX DEPARTMENT
#     GOVT. OF INDIA
#     SANJAY KUMAR PRAJAPATI
#     DUKHIYA PRASHAD PRAJAPATI
#     02/06/1990
#     Permanent Account Number
#     BJQPP5524G
#     """

# # def extract_text(image_path):
# #     print(" OCR STUB ACTIVE")
# #     return """
# #     INCOME TAX DEPARTMENT
# #     GOVT. OF INDIA
# #     SANJAY KUMAR PRAJAPATI
# #     DUKHIYA PRASHAD PRAJAPATI
# #     02/06/1990
# #     Permanent Account Number
# #     BJQPP5524G
# #     """

# ===============================================
from paddleocr import PaddleOCR

ocr = PaddleOCR(
    lang="en",
    use_angle_cls=True,
    enable_mkldnn=False
)

def extract_text(image_path):
    result = ocr.ocr(image_path)
    if not result:
        return ""

    text = " ".join([line[1][0] for page in result for line in page])
    return text
# ===============================================

