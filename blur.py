# import cv2

# x1, y1 = 0, 0  # 시작 좌표

# # userdata 회훈씨의 의견대로 이미지를 전달!
# def mouse_event(event, x, y, flags, userdata):
#     global x1, y1
    
#     # 마우스 왼쪽 버튼 누름
#     if event == cv2.EVENT_LBUTTONDOWN:
#         x1, y1 = x, y

#     # 드래그 중
#     elif event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
#         display = userdata.copy()
#         cv2.rectangle(display, (x1, y1), (x, y), (0, 255, 0), 2)
#         cv2.imshow("Viewer", display)

#     # 마우스 왼쪽 버튼 뗌
#     elif event == cv2.EVENT_LBUTTONUP:        
#         left, right = sorted((x1, x))
#         top, bottom = sorted((y1, y))    
            
#         # numpy의 설계는 대량데이터의 연산을 위한 목적이므로
#         # 메모리 절약과 빠른 작업을 위해
#         # 슬라이싱의 기본 동작은 복사X, view 생성 O
#         blur = userdata[top:bottom, left:right].copy()
#         blur = cv2.blur(blur,(10,10))

#         if blur.size == 0:
#             print("선택 영역이 너무 작거나 잘못되었습니다.")
#             return

#         cv2.imshow("Blur", blur)

# if __name__ == "__main__"  :
#     original = cv2.imread('img/ganadi.png')
#     if original is None:
#         print("이미지를 불러올 수 없습니다. 경로를 확인하세요")
#         exit()

#     cv2.imshow("Viewer", original)
#     cv2.setMouseCallback("Viewer", mouse_event, original)

#     # ret = cv2.waitKey(0)
#     # print(ret)

#     # cv2.destroyAllWindows()

# import cv2

# brush_size = 30

# def mouse(event, x, y, flags, target):

#     # 드래그 중
#     if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
#         # 브러시 영역 계산
#         x1 = max(0, x - brush_size)
#         y1 = max(0, y - brush_size)

#         x2 = min(target.shape[1], x + brush_size)
#         y2 = min(target.shape[0], y + brush_size)

#         # 영역 추출
#         roi = target[y1:y2, x1:x2]

#         # 블러 처리
#         blur = cv2.GaussianBlur(roi, (11, 11), 0)

#         # 다시 넣기
#         target[y1:y2, x1:x2] = blur

# import cv2

# brush_size = 30
# kernek_size=(11,11)

# def changeBrushSize(size) :
#     global brush_size
#     brush_size = size

# def changekernelSize(size) :
#     global kernel_size
#     kernel_size = (size, size)
#     if size % 2==1:    
#        size=size+1 
#     cv2.createTrackbar("kernel_size", "Blur Paint", size-1)  
#     # kernel_size = (size, size)
#     # cv2.createTrackbar("kernel_size", "Blur Paint", size)  
    
#     # if size % 2==0:
#     #         kernel_size = (size,size) 
# #def setBrushSize

# def mouse(event, x, y, flags, target):

#     # 드래그 중
#     if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
#         # 브러시 영역 계산
#         x1 = max(0, x - brush_size)
#         y1 = max(0, y - brush_size)

#         x2 = min(target.shape[1], x + brush_size)
#         y2 = min(target.shape[0], y + brush_size)

#         # 영역 추출
#         roi = target[y1:y2, x1:x2]

#         # 블러 처리
#         blur = cv2.GaussianBlur(roi, (11, 11), 0)

#         # 다시 넣기
#         target[y1:y2, x1:x2] = blur

# import cv2

# brush_size = 30
# kernel_size = (11, 11)

# def changeBrushSize(size) :
#     global brush_size
#     brush_size = size
    
# def changeKernelSize(size) :
#     global kernel_size
#     kernel_size = (size, size)
    
#     # 이벤트 핸들러에서 다시 이벤트를 발생시키는 구조가 불안정한 동작의 원인으로 추정.
#     # 짝수일 때 pos변경하는 처리를 main으로 이동. 
#     '''
#     if size % 2 == 0 :
#         size = size + 1
#         kernel_size = (size, size)
#         cv2.setTrackbarPos("kernel_size", "Blur Paint", 99)    
#         return
#     else :
#         kernel_size = (size, size)
#     ''' 
#     #if size % 2 == 1 : 
#     #    kernel_size = (size, size)
    
    
# #def setBrushSize

# def mouse(event, x, y, flags, target):

#     # 드래그 중
#     if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
#         # 브러시 영역 계산
#         x1 = max(0, x - brush_size)
#         y1 = max(0, y - brush_size)

#         x2 = min(target.shape[1], x + brush_size)
#         y2 = min(target.shape[0], y + brush_size)

#         # 영역 추출
#         roi = target[y1:y2, x1:x2]

#         # 블러 처리
#         blur = cv2.GaussianBlur(roi, kernel_size, 0)

#         # 다시 넣기
#         target[y1:y2, x1:x2] = blur

import cv2

brush_size = 30
kernel_size = (11, 11)

def changeBrushSize(size) :
    global brush_size
    brush_size = size
    
def changeKernelSize(size) :
    global kernel_size
    kernel_size = (size, size)
            
def handle_blur(event, x, y, flags, userdata):

    # 드래그 중
    if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
        base = userdata["base"]
        display = userdata["display"]

        # 브러시 영역 계산
        x1 = max(0, x - brush_size)
        y1 = max(0, y - brush_size)

        x2 = min(display.shape[1], x + brush_size)
        y2 = min(display.shape[0], y + brush_size)

        # 영역 추출
        roi = display[y1:y2, x1:x2]

        # 블러 처리
        blur = cv2.GaussianBlur(roi, kernel_size, 0)

        # 다시 넣기
        display[y1:y2, x1:x2] = blur
        base[:] = display
