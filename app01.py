# import cv2
# import sys

# x1, y1 = 0, 0 

# def mouse_event(event, x, y, flags, userdata):
#     global x1, y1
    
#     if event == cv2.EVENT_LBUTTONDOWN:
#         x1, y1 = x, y

#     elif event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
#         display = userdata.copy()
#         cv2.rectangle(display, (x1, y1), (x, y), (0, 255, 0), 2)
#         cv2.imshow("Viewer", display)

#     elif event == cv2.EVENT_LBUTTONUP:        
#         left, right = sorted((x1, x))
#         top, bottom = sorted((y1, y))    
            
#         crop = userdata[top:bottom, left:right].copy()

#         if crop.size == 0:
#             print("선택 영역이 너무 작거나 잘못되었습니다.")
#             return

#         cv2.imshow("Crop", crop)

# if __name__ == "__main__"  :
#     original = cv2.imread('img/ganadi.png')
#     if original is None:
#         print("이미지를 불러올 수 없습니다. 경로를 확인하세요")
#         exit()

#     cv2.imshow("Viewer", original)
#     cv2.setMouseCallback("Viewer", mouse_event, original)

#     ret = cv2.waitKey(0)
#     print(ret)

#     cv2.destroyAllWindows()   



        
# file_name="img/ganadi.png"

# def main():
#     original = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)

#     for arg in sys.argv:
#        print(arg)

#     if original is None :
#        print("이미지를 열 수 없습니다")
#        exit()
       
#     '''   
#     ret, binary = cv2.threshold(original,100,255,cv2.THRESH_BINARY)   
    
#     cv2.imshow("Original",original)
#     cv2.imshow("Binary",binary) 
#     '''
    
#     gaussian_blur=cv2.GaussianBlur(original,(5,5),0)
#     edge=cv2.Canny(gaussian_blur,100,200)
#     edge=cv2.bitwise_not(edge)
    
#     cv2.imshow("Edge",edge)
#     cv2.waitKey(0) 
#     cv2.destroyAllWindows()
   
# if __name__=="__main__":
#     if len(sys.argv) >1:
#         file_name=sys.argv[1]
        
#     main()

import cv2
import sys
from crop import handle_crop
from blur import handle_blur

file_name = "img/ganadi.png"

def dispatch_mouse_event(event, x, y, flags, userdata) :
    # Ctrl 이 눌렸다면 crop
    if flags & cv2.EVENT_FLAG_CTRLKEY :
        handle_crop(event, x, y, flags, userdata)
    
    # Ctrl 이 눌리지 않았다면 Blur
    else :
        handle_blur(event, x, y, flags, userdata)


def main():
    original = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)

    if original is None:
        print("이미지를 열 수 없습니다")
        return

    images = {"base": original, "display": original.copy()}

    cv2.namedWindow("Target")
    cv2.setMouseCallback("Target", dispatch_mouse_event, images)
    
    while True:
        cv2.imshow("Target", images["display"])  # 변경
        if cv2.waitKey(1) == 13:
            break

    gaussian_blur = cv2.GaussianBlur(images["display"], (5, 5), 0)
    edge = cv2.Canny(gaussian_blur, 100, 200)
    cv2.imshow("Target", edge)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__" :
    if len(sys.argv) > 1 :
        file_name = sys.argv[1]
        
    main()