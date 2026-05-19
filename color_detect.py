import cv2
import numpy as np
import argparse
import sys

def get_args():
    parser = argparse.ArgumentParser(description="Color Detection Project")
    parser.add_argument("--image", required=True, help="Path to input image")
    return parser.parse_args()

# Global variables
image = None
hsv = None

def nothing(x):
    pass

def pick_color(event, x, y, flags, param):
    global hsv
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel = hsv[y, x]
        # Get the H, S, V values of the clicked pixel
        h, s, v = pixel
        
        # Calculate a range for the color with some margin
        h_lower = max(0, h - 10)
        h_upper = min(179, h + 10)
        s_lower = max(0, s - 50)
        s_upper = min(255, s + 50)
        v_lower = max(0, v - 50)
        v_upper = min(255, v + 50)
        
        cv2.setTrackbarPos("LH", "Trackbars", h_lower)
        cv2.setTrackbarPos("LS", "Trackbars", s_lower)
        cv2.setTrackbarPos("LV", "Trackbars", v_lower)
        
        cv2.setTrackbarPos("UH", "Trackbars", h_upper)
        cv2.setTrackbarPos("US", "Trackbars", s_upper)
        cv2.setTrackbarPos("UV", "Trackbars", v_upper)
        print(f"Picked color at ({x},{y}). HSV: {pixel}. Updated trackbars.")

def main():
    global image, hsv
    args = get_args()
    
    # Read image
    raw_image = cv2.imread(args.image)
    if raw_image is None:
        print(f"ERROR: Image not found at {args.image}")
        sys.exit(1)
        
    print("Image loaded successfully")
    
    # Scale down if the image is too large for the screen
    max_dim = 600
    h, w = raw_image.shape[:2]
    if max(h, w) > max_dim:
        scale = max_dim / max(h, w)
        image = cv2.resize(raw_image, (int(w * scale), int(h * scale)))
    else:
        image = raw_image.copy()

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    cv2.namedWindow("Trackbars", cv2.WINDOW_NORMAL)
    cv2.namedWindow("Original")
    
    # Set mouse callback on Original window
    cv2.setMouseCallback("Original", pick_color)
    
    # Create trackbars
    cv2.createTrackbar("LH", "Trackbars", 0, 179, nothing)
    cv2.createTrackbar("LS", "Trackbars", 0, 255, nothing)
    cv2.createTrackbar("LV", "Trackbars", 0, 255, nothing)

    cv2.createTrackbar("UH", "Trackbars", 179, 179, nothing)
    cv2.createTrackbar("US", "Trackbars", 255, 255, nothing)
    cv2.createTrackbar("UV", "Trackbars", 255, 255, nothing)
    
    print("\n--- Controls ---")
    print("Click on the 'Original' window to pick a color and auto-set trackbars.")
    print("Adjust trackbars to fine-tune the mask.")
    print("Press 'ESC' to exit.")
    print("----------------\n")

    while True:
        lh = cv2.getTrackbarPos("LH", "Trackbars")
        ls = cv2.getTrackbarPos("LS", "Trackbars")
        lv = cv2.getTrackbarPos("LV", "Trackbars")

        uh = cv2.getTrackbarPos("UH", "Trackbars")
        us = cv2.getTrackbarPos("US", "Trackbars")
        uv = cv2.getTrackbarPos("UV", "Trackbars")

        lower = np.array([lh, ls, lv])
        upper = np.array([uh, us, uv])

        # Create mask based on trackbar bounds
        mask = cv2.inRange(hsv, lower, upper)
        
        # Apply mask to original image
        result = cv2.bitwise_and(image, image, mask=mask)

        cv2.imshow("Original", image)
        cv2.imshow("Mask", mask)
        cv2.imshow("Detected", result)

        key = cv2.waitKey(1) & 0xFF
        if key == 27: # ESC key
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()