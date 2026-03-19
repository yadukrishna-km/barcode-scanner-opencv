# Import required libraries
from imutils.video import VideoStream
from pyzbar import pyzbar
import datetime
import imutils
import time
import cv2
import webbrowser

# Start video stream
print("[INFO] Starting camera...")
vs = VideoStream(src=0).start()
time.sleep(2.0)

# Open CSV file
csv = open("barcodes.csv", "w")
found = set()   # To avoid duplicate scans

try:
    while True:
        # Read frame
        frame = vs.read()

        # Safety check
        if frame is None:
            print("❌ Failed to grab frame")
            break

        # Resize frame
        frame = imutils.resize(frame, width=400)

        # Detect QR / Barcode
        barcodes = pyzbar.decode(frame)

        for barcode in barcodes:
            # Get position
            (x, y, w, h) = barcode.rect

            # Draw rectangle
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

            # Decode data
            barcodeData = barcode.data.decode("utf-8")
            barcodeType = barcode.type

            # Display text
            text = f"{barcodeData} ({barcodeType})"
            cv2.putText(frame, text, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                        (0, 0, 255), 2)

            # Process only new scans
            if barcodeData not in found:
                print(f"[INFO] Detected: {barcodeData}")

                # Save to CSV
                csv.write(f"{datetime.datetime.now()},{barcodeData}\n")
                csv.flush()
                found.add(barcodeData)

                # 🔥 Smart Handling

                # 1. If URL → open browser
                if barcodeData.startswith("http"):
                    print("[INFO] Opening URL...")
                    webbrowser.open(barcodeData)

                # 2. If numeric barcode → search in Google
                elif barcodeData.isdigit():
                    print("[INFO] Product Barcode Detected")
                    search_url = f"https://www.google.com/search?q={barcodeData}"
                    webbrowser.open(search_url)

                # 3. Other data
                else:
                    print("[INFO] Text Data:", barcodeData)

        # Show output
        cv2.imshow("Barcode & QR Scanner", frame)

        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

except KeyboardInterrupt:
    print("\n[INFO] Interrupted by user")

# Cleanup
print("[INFO] Closing...")
csv.close()
cv2.destroyAllWindows()
vs.stop()