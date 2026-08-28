EXPLANATION_TEMPLATES = {
    "gps_metadata": "This photo's metadata contains GPS coordinates ({lat}, {lon}).",
    "background_text": "Readable text was found near ({x}, {y}).",
    "document_exposure": "A {object_class} with document-like text was detected.",
    "unrecognized_face": "A face was detected that doesn't match your reference photo.",
}
def generate_explanation(flag_type, context):
    return EXPLANATION_TEMPLATES.get(flag_type, "A potential privacy issue was detected.").format(**context)

if __name__ == '__main__':
    print('Testing reasoning engine:')
    print(generate_explanation("document_exposure", {"object_class": "laptop"}))
