"""
Task 2: Interactive Shape & Text Drawing Menu

Write a Python script using OpenCV (cv2) that loads an image from a user-provided path and displays a menu with options to draw a Line (1), Rectangle (2), Circle (3), Text (4), or Exit (5).

Requirements:

    Accept coordinate pairs (x, y) using tuple(map(int, input(...).split())).

    Use cv2.LINE_AA for smooth edges where applicable.

    Handle invalid menu choices by re-prompting via a recursive menu function.

    Provide a save() option to save the modified image (cv2.imwrite()), and display the final result using cv2.imshow(), cv2.waitKey(0), and cv2.destroyAllWindows().
"""
import cv2 as cv2
def save(out):
    if int(input("Want to save picture? 1: Yes\n")) == 1:
        name = input("Enter file name: ")
        cv2.imwrite(f"{name}.jpg", out)
        print("Image saved")
    else:
        pass

def draw_menu():
    img = cv2.imread(input("Image path: "))
    #img = cv.imread('CV/1.jpg')
    o=int(input("1:Line \n 2:Rectangle \n 3:Circle \n 4:Text \n 5:Exit"))
    if o == 1:
        p1 = tuple(map(int, input("Enter x1 y1: ").split()))
        p2 = tuple(map(int, input("Enter x2 y2: ").split()))
        out = cv2.line(img, p1, p2, (255, 255, 255))
        save(out)

    elif o == 2:
        p1 = tuple(map(int, input("Enter x1 y1: ").split()))
        p2 = tuple(map(int, input("Enter x2 y2: for diagonal opposite").split()))
        out=cv.rectangle(img,p1,p2,(255,255,255),3,lineType=cv2.LINE_AA)
        save(out)

    elif o == 3:
        c1 = tuple(map(int, input("Enter x1 y1: ").split()))
        r=int(input("Enter radius : "))
        c=cv.circle(img,c1,r,(255,255,255),3)
        save(out)

    elif o == 4:
        org = tuple(map(int, input("Enter x y: ").split()))
        text = input("Enter text: ")
        out= cv2.putText(img,text,org,cv2.FONT_HERSHEY_SIMPLEX, 1,(255, 255, 255), 2,lineType=cv2.LINE_AA)
        save(out)

    elif o == 5:
        pass
    else:
        print("Try again")
        return draw_menu()
    if out is not None:
        cv2.imshow("result", out)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

draw_menu()