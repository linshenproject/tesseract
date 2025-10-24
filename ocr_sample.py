import cv2

image_path = 'D:\\tesseract\\ocr_photo.png'
image = cv2.imread(image_path)

if image is None:
    print(f"无法加载图像，请检查路径：{image_path}")
else:
    cv2.imshow('Image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
