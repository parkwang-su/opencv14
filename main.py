# from rps import game,capture,train,evaluate

# # main.py 파일을 실행시키면, game 메뉴가 출력됩니다.
# # 1. 가위, 바위, 보 사진찍기
# # 2. train/test set 분류
# # 3. 모델 학습
# # 4. 가위 바위 보 게임 시작

# # => 사용자가 1~4 중에 실행하고자 하는 메뉴를 선택하면
# #    해당 기능을 실행 하도록 변경해보세요.
# print("1. 가위,바위,보 사진찍기\n")
# print("2. train/test set 분류\n")
# print("3. 모델 학습\n")
# print("4. 가위 바위 보 게임 시작")
# actnum=input("원하는 작업을 번호를 입력하세요:")

# game.main()

from rps import *
# from test import test_match

def main():

    while True:
        choice = game.show_menu()

        match choice:
            case "1": capture.run()
            case "2": prepare_dataset.run()
            case "3": train.run()
            case "4": game.run()
            case "7": model_transfer.run()
            case "8": train_transfer.run()
            case "9": evaluate.run()
            case "0": break
            case _: print("잘못된 메뉴입니다.")

if __name__ == "__main__":
    main()
    # x,y=map(int,input("x,y좌표를 입력하세요:").split(","))
    # print(test_match( (x,y) ))