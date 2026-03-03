import cv2
from pyzbar import pyzbar
import datetime

def scan_and_display(frame):
    barcodes = pyzbar.decode(frame)
    for barcode in barcodes:
        x, y , w, h = barcode.rect
        # Draw bounding box
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

        # Decode barcode data
        barcode_data = barcode.data.decode('utf-8')
        barcode_type = barcode.type

        # Put text on the frame
        text = f'{barcode_data} ({barcode_type})'
        cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Print to terminal (you can replace this with DB insert)
        print(f"[{datetime.datetime.now()}] Found: {barcode_data} - Type: {barcode_type}")

    return frame

def main():
    cap = cv2.VideoCapture(1)  # Change to 1 if external webcam, or PiCam config

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = scan_and_display(frame)

        cv2.imshow("Barcode Scanner", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
