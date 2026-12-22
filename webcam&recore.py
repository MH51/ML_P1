
def main():

    import cv2
    cap = cv2.VideoCapture(0)
    u=int(input("1:Camera \n 2:Record \n 3:View  \n Press q to Exit "))

    if u == 1:
        if not cap.isOpened():
            raise RuntimeError("Could not open webcam.")
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            cv2.imshow("Webcam", frame)
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
                break
        cap.release()
        cv2.destroyAllWindows()
    elif u== 2:
            # Get the default frame width and height
        frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # Define the codec and create VideoWriter object
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (frame_width, frame_height))

        while True:
            ret, frame = cap.read()

            # Write the frame to the output file
            out.write(frame)

            # Display the captured frame
            cv2.imshow('Camera', frame)

            # Press 'q' to exit the loop
            if cv2.waitKey(1) == ord('q'):
                break

        # Release the capture and writer objects
        cap.release()
        out.release()
        cv2.destroyAllWindows()
main()