# 需求：持续提示用户输入一个数字，并对数字进行平方运算，如果平方运算小于50，则停止输入
# 持续输入
while True:
    num = int(input("请输入一个数："))
    # 平方运算
    result = num ** 2
    # 打印结果
    print(f"数字{num}的平方为{result}")
    # 判断
    if result < 50:
        print("平方运算结果小于50，程序结束")
        break