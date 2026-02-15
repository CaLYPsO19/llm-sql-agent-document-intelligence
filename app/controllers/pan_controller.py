import json
# from flask import request, jsonify
# from app.services.mcp.context import MCPContext
# from app.services.mcp.orchestrator import run_mcp

# def verify_pan():
#     context = MCPContext()

#     context.user_input = "Verify PAN document"
#     context.image = request.files.get("image")

#     context = run_mcp(context)

#     return jsonify({
#         "document_type": context.document_type,
#         "extracted_fields": context.extracted_fields
#     })

from flask import request, jsonify
from app.services.mcp.context import MCPContext
from app.services.mcp.orchestrator import run_mcp
import os
import uuid

import re

def parse_indexed_array(form, field_name):
    values = {}

    for key, value in form.items():
        match = re.fullmatch(rf"{field_name}\[(\d+)\]", key)
        if match:
            values[int(match.group(1))] = value

    return [values[k] for k in sorted(values)]


def verify_pan():
    if "image" not in request.files:
        return jsonify({"error": "image file is required"}), 400

    image = request.files["image"]

    filename = f"{uuid.uuid4()}_{image.filename}"
    image_path = os.path.join("/tmp", filename)
    image.save(image_path)

    context = MCPContext()
    context.user_input = "Verify PAN document"
    context.image_path = image_path  

    context = run_mcp(context)

    return jsonify({
        "document_type": context.document_type,
        "extracted_fields": context.extracted_fields
    })


def verify_driving_license():
    if "image" not in request.files:
        return jsonify({"error": "image file required"}), 400
    
    image = request.files("image")

    filename = f"{uuid.uuid4()}_{image.filename}"
    image_path = os.path.join()("/tmp", filename)
    image.save(image_path)
    context = MCPContext()
    context.user_input = "Verify driving license"
    context.image_path = image_path
    context = run_mcp(context)

    return jsonify({
        "document_type": context.document_type,
        "extracted_fields": context.extracted_fields
    })


def verify_document():
    if "image" not in request.files:
        return jsonify({"error": "image file is required"}), 400
    
    image = request.files["image"]
    question = request.form.get("question")
    # fields = request.form.get("fields")
    fields = parse_indexed_array(request.form, "fields")
    file_return_type = request.form.get("file_return_type")

    filename = f"{uuid.uuid4()}_{image.filename}"
    image_path = os.path.join("/tmp", filename)
    image.save(image_path)    

    if image:
        image_buffer = image.stream
        image_content = image_buffer.read()
        image_buffer.seek(0)
        # print("image buffer----->", image_content)
    
    print("question----->", question)
    print("fields----->", fields)
    print("file_return_type----->", file_return_type)
    context = MCPContext()
    context.user_input = question
    context.image_path = image_path
    context = run_mcp(context)
    filtered_fields = {k: v for k, v in context.extracted_fields.items() if k in fields}
    filtered_fields = {field: context.extracted_fields.get(field, None) for field in fields}

    print("filtered_fields----->", filtered_fields)
    print("matched count:", len(filtered_fields), "expected count:", len(fields))

    return jsonify({
        "answer": context.document_type,
        "extracted_fields": filtered_fields
    })


    # return jsonify({"message": "success"}), 200


    