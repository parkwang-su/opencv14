import sys
import cv2
import numpy as np

file_name = "img/tomato.png"

# def getHSV

def main() :
    original = cv2.imread(file_name)
    if original is None :
        print("이미지 불러오기 실패")
        return
    
    # result1=cv2.bitwise_and(original,original,mask=red_mask)
    
    
    # 1. 그레이 스케일 변환
    # gray = cv2.cvtColor(result1, cv2.COLOR_BGR2GRAY)
    
    hsv = cv2.cvtColor(original, cv2.COLOR_BGR2HSV)
        
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([15, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red, upper_red)
    
    lower_red2 = np.array([175, 100, 100])
    upper_red2 = np.array([180, 255, 255])
    mask2= cv2.inRange(hsv, lower_red2, upper_red2)
    
    red_mask=mask1|mask2
    
    # 2. 노이즈 제거(Blur)
    # blur = cv2.GaussianBlur(red_mask, (5, 5), 0)
    
    # 3. 이진화
    # _, binary = cv2.threshold(blur, 240, 255, cv2.THRESH_BINARY_INV)
    
    # 4. 윤곽선 검출
    contours, _ = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 5. 윤곽선 그리기
    result = original.copy()
    
    for cnt in contours:
        area=cv2.contourArea(cnt)
        if area < 10000 or area>50000:
            continue
        cv2.drawContours(result, [cnt], -1, (0, 255, 0), 3)
    result = cv2.resize(result,None, fx=0.5,fy=0.5)
    # 6. 결과 출력
    cv2.imshow("Result", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__" :
    if len(sys.argv) > 1 :
        file_name = sys.argv[1]
        
    main()