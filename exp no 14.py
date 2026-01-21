import cv2
import numpy as np

# Read the input image
image = cv2.imread(r"C:\Users\amuth.AMUTHAVALLI\OneDrive\Desktop\cv.jpg")

if image is None:
    print("Image not found")
else:
    rows, cols = image.shape[:2]

    # Select 4 points from the original image
    src_points = np.float32([
        [50, 50],
        [cols - 50, 50],
        [50, rows - 50],
        [cols - 50, rows - 50]
    ])

    # Select corresponding points in output image
    dst_points = np.float32([
        [0, 0],
        [cols, 0],
        [0, rows],
        [cols, rows]
    ])

    # Get perspective transformation matrix
    perspective_matrix = cv2.getPerspectiveTransform(src_points, dst_points)

    # Apply perspective transformation
    perspective_image = cv2.warpPerspective(image, perspective_matrix, (cols, rows))

    # Display images
    cv2.imshow("Original Image", image)
    cv2.imshow("Perspective Transformed Image", perspective_image)

    # Save output image
    cv2.imwrite("perspective_image.jpg", perspective_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
