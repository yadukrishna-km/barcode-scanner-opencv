import webbrowser
from pyzbar import pyzbar
import cv2

# Load image
image = cv2.imread("test.png")

# Decode barcodes
barcodes = pyzbar.decode(image)

for barcode in barcodes:
    (x, y, w, h) = barcode.rect
    
    # Draw rectangle
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Convert data
    barcodeData = barcode.data.decode("utf-8")
    barcodeType = barcode.type

    # Display text
    text = f"{barcodeData} ({barcodeType})"
    cv2.putText(image, text, (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                (0, 0, 255), 2)

    print("Detected:", barcodeData)

# Show image
cv2.imshow("Result", image)
cv2.waitKey(0)
cv2.destroyAllWindows()