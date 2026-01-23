backpacker = {"宝剑":"近战伤害+10","枫木弓":"远程伤害+5","铁盾":"抵挡近战伤害,且造成-5反伤"}
Ghost_blood = 100
your_blood = 100
d=1
name = input("给你的角色取一个名字吧")

def baojian(a):
    if a:
        print("成功使用道具——铁剑，等待判定")
def fengmugong(b):
    if b:
        print('成功使用道具——枫木弓')

def tiedun(c):
    if c:
        print('使用了道具“铁盾”')

while Ghost_blood >0 and your_blood > 0 :
    a = 0
    b = 0
    c = 0
    print(f"第{d}回合")
    zhaoshi = input ("你打算使用：1、宝剑 2、枫木弓 3、铁盾")
    if zhaoshi == "1" :
        baojian(1)
        b = 1
        Ghost_blood = Ghost_blood-10
    if zhaoshi == "2" :
        fengmugong(1)
        Ghost_blood = Ghost_blood-5
        print("幽灵血量-5")
    if zhaoshi == "3" :
        tiedun(1)
        a = 1

    print("幽灵正在进攻")

    import random
    Ghost = random.randint(1, 3)
    if Ghost == 1:
        if a == 1:
            print("攻击失败")
            Ghost_blood = Ghost_blood-5
            print("幽灵血量-5")
        else:
            print("幽灵对你造成10点伤害")
            your_blood = your_blood-10
    if Ghost == 2:
        your_blood = your_blood - 5
        print("幽灵使用穿透攻击对你造成5点伤害")
    if Ghost == 3:
        print("幽灵使用防御")
        if b == 1:
            Ghost_blood = Ghost_blood+10
            your_blood = your_blood-5
            c = 1

    if b == 1 and c == 0:
        print("铁剑使用成功，幽灵血量-10")

    if b == 1 and c == 1:
        print("铁剑攻击失败,造成5点反伤")

    print(f"{name}血量",your_blood)
    print("幽灵血量",Ghost_blood)
    d = d+1
if your_blood>Ghost_blood:
    print("游戏获胜")
if your_blood<Ghost_blood:
    print("游戏失败")
if your_blood==Ghost_blood:

    print("游戏平局")
