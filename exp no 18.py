import cv2

# Read the input image
image = cv2.imread(r"C:\Users\amuth.AMUTHAVALLI\OneDrive\Desktop\cv.jpg")

# Check if image is loaded
if image is None:
    print("Error: Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", image)

    # Select Region of Interest (ROI)
    # Format: image[y1:y2, x1:x2]
    roi = image[100:300, 150:350]

    # Paste ROI to another location in the same image
    image[20:220, 20:220] = roi

    # Display ROI and modified image
    cv2.imshow("Cropped ROI", roi)
    cv2.imshow("ROI Copied & Pasted Image", image)

    # Save output image
    cv2.imwrite("roi_output.jpg", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
