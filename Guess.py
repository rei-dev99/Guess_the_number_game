import random

print("Guess the number game へようこそ！乱数を当てられるかな？")

canContinue = True
while canContinue:
    min_value = int(input("最小値を入力してください。"))
    max_value = int(input("最大値を入力してください。"))
    
    if min_value < max_value:
        canContinue = False
        rng = random.randint(min_value, max_value)
        guess = int(input(f"{min_value}〜{max_value}の間で乱数を生成したので当ててください。3回答えることができます。"))
        
        count = 1
        while count <= 3:
            if rng == guess:
                print(f"正解。乱数は{rng}です。やったね！また遊んでね！")
                break
            elif count == 3:
                print(f"残念。乱数は{rng}です。また遊んでね！")
                break
            else:
                count += 1
                guess = int(input(f"不正解。残り{4 - count}回で当ててね！"))
    else:
        print("最小値と最大値の入力からやり直してください。")
