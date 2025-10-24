from PIL import Image
import pytesseract
import cv2

# 图像预处理
def preprocess_image(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 灰度化
    _, binary = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)  # 二值化
    return binary

# OCR识别
def ocr_recognition(image_path):
    processed_image = preprocess_image(image_path)
    text = pytesseract.image_to_string(processed_image, lang='eng')  # 识别英文文本
    return text.strip()

# 测试验证
def test_ocr():
    expected_text = "Hello, World!"
    actual_text = ocr_recognition("screenshot.png")

    assert expected_text == actual_text, f"Expected: {expected_text}, Actual: {actual_text}"
    print("Test Passed!")

# 运行测试
test_ocr()