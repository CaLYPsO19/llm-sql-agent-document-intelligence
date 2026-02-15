# class MCPContext:
#     def __init__(self):
#         self.user_input = None
#         self.intent = None
#         # SQL
#         self.sql_result = None
#         # Document
#         self.image = None
#         self.ocr_text = None
#         self.document_type = None
#         self.extracted_fields = {}

class MCPContext:
    def __init__(self):
        self.user_input = None
        self.intent = None
        self.image = None
        self.image_path = None

        self.ocr_text = None
        self.document_type = None
        self.extracted_fields = {}
