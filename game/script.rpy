# 이 파일에 게임 스크립트를 입력합니다.

# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"

# 게임에서 사용할 캐릭터를 정의합니다.
define name = Character('박찬영', color="#ffffff")
define heroine_1 = Character('고토 히토리', color="#ff88aa")
define heroine_2 = Character('아리', color="#ff0000")

image cow = "cow.png"

image main = "main.png"

image heroine_1 = "heroine_1.png"

image heroine_2 = "heroine_2.png"
# 여기에서부터 게임이 시작합니다.
label start:

    name "아, 여기가 어디지."

    show main
    name "나의 꿈을 펼칠 곳인가."

    name "누구를 선택하시겠습니까?"
    hide main

    show heroine_1 at left
    show heroine_2 at right

    menu:
        "1. 악기를 잘 다루는 아이":
            hide main
            hide heroine_1
            hide heroine_2
            jump heroine_1
        "2. 여우를 닮은 아이":
            hide main
            hide heroine_1
            hide heroine_2
            jump heroine_2

    jump bad_end

label heroine_1:
    show heroine_1
    heroine_1 "나를 선택해줬구나."

    return

label heroine_2:
    show heroine_2
    heroine_2 "나를 선택해줬구나."

    return

label bad_end:

    hide main
    show cow
    "호반우" "눈을 떴구나 다시 감아라."

    return
