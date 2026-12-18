'''
import cv2

original=cv2.imread('img/ganadi.png')

if original is None:
    print("이미지를 불러올 수 없습니다.경로를 확인하세요")
    exit()

x1, y1 = 0, 0  # 시작 좌표

# userdata 회훈씨의 의견대로 이미지를 전달!
def mouse_event(event, x, y, flags, userdata):
    global x1, y1
    
    # 마우스 왼쪽 버튼 누름
    if event == cv2.EVENT_LBUTTONDOWN:
        x1, y1 = x, y

    # 드래그 중
    elif event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
        display = original.copy()
        cv2.rectangle(display, (x1, y1), (x, y), (0, 255, 0), 2)
        cv2.imshow("Viewer", display)

    # 마우스 왼쪽 버튼 뗌
    elif event == cv2.EVENT_LBUTTONUP:        
        left, right = sorted((x1, x))
        top, bottom = sorted((y1, y))    
            
        # numpy의 설계는 대량데이터의 연산을 위한 목적이므로
        # 메모리 절약과 빠른 작업을 위해
        # 슬라이싱의 기본 동작은 복사X, view 생성 O
        crop = userdata[top:bottom, left:right].copy()

        if crop.size == 0:
            print("선택 영역이 너무 작거나 잘못되었습니다.")
            return

        cv2.imshow("Crop", crop)

cv2.imshow("Viewer", original)
cv2.setMouseCallback("Viewer", mouse_event, original)
ret = cv2.waitKey(0)
print(ret)

cv2.destroyAllWindows()
'''
# import cv2
# #from crop import mouse_event
# # import crop
# import blur

# original=cv2.imread('img/ganadi.png')

# if original is None:
#     print("이미지를 불러올 수 없습니다.경로를 확인하세요")
#     exit()
    
# height,width,_=original.shape
# #a/b ->나누기
# #a//b -> 나눈기의 몫
# #a%b -> 나누기의 나모지
# center=(width//2,height//2)
# #회전 행렬 생성(중심좌표.,회전각도,배율)
# matrix=cv2.getRotationMatrix2D(center,45,1.0)
# rotated=cv2.warpAffine(original, matrix, (width, height))

# blur=cv2.blur(original,(7,7))
# #gaussian_blur=cv2.GaussianBlur(original,(7,7),0)
# cv2.imshow("Blur",blur)

# gray=cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)

# cv2.imshow("Original",original)  
# cv2.imshow("GrayScale",gray)  
# cv2.imshow("Viewer",original)
# #cv2.setMouseCallback("Viewer", mouse_event, original)
# cv2.setMouseCallback("Viewer", blur.mouse_event, original)
# ret=cv2.waitKey(0)
# print(ret)
# cv2.destroyAllWindows()

# import cv2
# import blur

# original = cv2.imread('img/ganadi.png')

# if original is None :
#     print("이미지를 열 수 없습니다")
#     exit()

# #def onChange(value) :
# #    blur.brush_size = value 
    
# cv2.namedWindow("Blur Paint")
# cv2.setMouseCallback("Blur Paint", blur.mouse, original)
# cv2.createTrackbar("brush_size", "Blur Paint", 50, 100,  blur.changeBrushSize)
# cv2.createTrackbar("kernel_size", "Blur Paint", 11, 100,  blur.changeKernelSize)

# while True:
#     cv2.imshow("Blur Paint", original)
#     key = cv2.waitKey(1)
#     if key == 27:  # ESC
#         break
    
#     pos = cv2.getTrackbarPos("kernel_size", "Blur Paint")
#     if pos % 2 == 0 :
#         pos = cv2.setTrackbarPos("kernel_size", "Blur Paint", pos + 1)
        
# cv2.destroyAllWindows()

import cv2
import sys

file_name="img/ganadi.png"

def main():
    original = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)

    for arg in sys.argv:
       print(arg)

    if original is None :
       print("이미지를 열 수 없습니다")
       exit()
       
    '''   
    ret, binary = cv2.threshold(original,100,255,cv2.THRESH_BINARY)   
    
    cv2.imshow("Original",original)
    cv2.imshow("Binary",binary) 
    '''
    
    gaussian_blur=cv2.GaussianBlur(original,(5,5),0)
    edge=cv2.Canny(gaussian_blur,100,200)
    edge=cv2.bitwise_not(edge)
    
    cv2.imshow("Edge",edge)
    cv2.waitKey(0) 
    cv2.destroyAllWindows()
   
if __name__=="__main__":
    if len(sys.argv) >1:
        file_name=sys.argv[1]
        
    main()