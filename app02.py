#app.py
import cv2
import sys
import numpy as np

file_name = "img/tomato.png"

def main():
    original = cv2.imread(file_name)
    
    if original is None :
        print("이미지 읽기 실패")
        return
    
    hsv = cv2.cvtColor(original, cv2.COLOR_BGR2HSV)
    
    # lower_orange = np.array([50, 100, 100])
    # upper_orange = np.array([120, 255, 255])
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([15, 255, 255])
    lower_red2 = np.array([175, 100, 100])
    upper_red2 = np.array([180, 255, 255])
    # lower_green = np.array([45, 100, 100])
    # upper_green = np.array([70, 255, 255])
    
    mask1 = cv2.inRange(hsv, lower_red, upper_red)
    mask2= cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask=mask1|mask2
    result=cv2.bitwise_and(original,original,mask=red_mask)
    
    cv2.imshow("Original", original)
    cv2.imshow("Mask", red_mask)
    cv2.imshow("Result", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__" :
    if len(sys.argv) > 1 :
        file_name = sys.argv[1]
        
    main()