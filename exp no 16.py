import cv2

# Read the input image
image = cv2.imread(r"C:\Users\amuth.AMUTHAVALLI\OneDrive\Desktop\cv.jpg")

if image is None:
    print("Image not found")
else:
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Sobel filter in X and Y direction
    sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

    # Convert to absolute values
    sobel_x = cv2.convertScaleAbs(sobel_x)
    sobel_y = cv2.convertScaleAbs(sobel_y)

    # Combine both directions
    sobel = cv2.addWeighted(sobel_x, 0.5, sobel_y, 0.5, 0)

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Sobel Edge Detection", sobel)

    cv2.imwrite("sobel_output.jpg", sobel)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
