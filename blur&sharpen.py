import cv2
import numpy as np


def ops():
    img = cv2.imread("CV/1.jpg")
    u = int(input("1:Blur \n 2:Shapen \n 3:Exit"))
    if u == 1:
        u1 = int(input("1:Median Blur \n 2:Box Blur \n 3:Exit"))
        if u1 == 1:
            out = cv2.medianBlur(img, 5)  # Odd number only
        elif u1 == 2:
            out = cv2.blur(img, (5, 5))  # Odd number only
        else:
            pass
    elif u == 2:
        kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
        # Apply the kernel to the image
        out = cv2.filter2D(img, -1, kernel)
    else:
        print("Try Again")
        return ops()
    if out is not None:
        cv2.imshow("Result", out)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

ops()

