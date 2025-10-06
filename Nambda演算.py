import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
import ast

def 用前须知():
    print ("""
            这个工具支持两种表达式的形式
           
            Lambda表达式 三种语法: 
            1: a                           # 或b/c/d等字母
            2: (λa.X)                      # X是一个 Lambda表达式
            3: (A B)                       # A、B是一个 Lambda表达式, 这中间 有且仅有 一个空格! 
                补充: 我们不支持 (A B C) , 或 (λx.xy) 的语法

            Lambda列表 三种语法: 
            1: ['变量', 'a']                # 或b/c/d等字母    
            2: ['抽象', 'a', X ]            # X是一个 Lambda列表
            3: ['应用', A , B ]             # A、B是一个 Lambda列表.
                补充: 我们使用了ast.literal_eval(), 所以这里直接当成定义列表即可
           
            补充: 刚打开的时候, 输入框里有一个计算 2 x 3 + 1 的Lambda表达式, 用来测试
        """)

def 创建主界面():
    # 创建主窗口
    主窗口 = tk.Tk()
    主窗口.title("Nambda 表达式")
    主窗口.geometry("600x400")

    # 设置窗口大小调整时组件自适应
    主窗口.columnconfigure(0, weight=1)  # 随窗口宽度拉伸
    主窗口.rowconfigure(0, weight=1)  # 第0行(显示屏)随窗口高度拉伸
    主窗口.rowconfigure(1, weight=0)  # 第1行(输入框)不拉伸, 保持固定高度
    主窗口.rowconfigure(2, weight=0)  # 第2行(按钮行1)不拉伸
    主窗口.rowconfigure(3, weight=0)  # 第3行(按钮行2)不拉伸

    # 创建主框架, 用于组织控件
    主框架 = ttk.Frame(主窗口, padding="15")  # 添加15像素的内边距
    主框架.grid(row=0, column=0, sticky="nsew")  # 使用grid布局, 填充整个窗口

    主框架.columnconfigure(0, weight=1)  # 框架的第0列随宽度拉伸
    主框架.rowconfigure(0, weight=1)  # 第0行(显示屏)随高度拉伸
    主框架.rowconfigure(1, weight=0)  # 第1行(输入框)不拉伸
    主框架.rowconfigure(2, weight=0)  # 第2行(按钮行1)不拉伸
    主框架.rowconfigure(3, weight=0)  # 第3行(按钮行2)不拉伸

    # 创建自定义字体, 增大字体大小
    自定义字体 = tkFont.Font(family="Arial", size=16)  # 设置字体为Arial, 大小16

    # 创建只读的文本显示区域
    显示屏 = tk.Text(主框架, wrap="word", state="disabled", height=10, font=自定义字体)
    显示屏.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)  # 填充并添加外边距

    # 添加滚动条
    滚动条 = ttk.Scrollbar(主框架, orient="vertical", command=显示屏.yview)
    滚动条.grid(row=0, column=1, sticky="ns")  # 放在文本框右侧, 垂直填充
    显示屏.config(yscrollcommand=滚动条.set)  # 关联滚动条和文本框

    # 创建输入框
    输入框 = tk.Text(主框架, font=自定义字体, height=3)  # 应用自定义字体
    输入框.grid(row=1, column=0, columnspan=2, sticky="ew", padx=5, pady=5)  # 横向填充

    # 创建按钮行框架
    按钮行1 = ttk.Frame(主框架)
    按钮行1.grid(row=2, column=0, columnspan=2, sticky="ew", padx=5, pady=5)  # 放在第2行, 横向填充

    按钮行2 = ttk.Frame(主框架)
    按钮行2.grid(row=3, column=0, columnspan=2, sticky="ew", padx=5, pady=5)  # 放在第3行, 横向填充

    return 主窗口, 主框架, 显示屏, 输入框, 按钮行1, 按钮行2

def Lambda式转列表(当前Lambda式):
    
    # 情况 1: 变量 (如 a, b, c)
    if len(当前Lambda式) == 1 and 当前Lambda式.isalpha():
        变量 = 当前Lambda式

        return ["变量", 变量]
    
    # 情况 2: Lambda 抽象 (λx.M)
    elif 当前Lambda式[0:2] == "(λ" and 当前Lambda式[2].isalpha() and 当前Lambda式[3] == "." and 当前Lambda式[-1] == ")":
        变量 = 当前Lambda式[2]
        函数式 = 当前Lambda式[4:-1]
        print (f"L转列 抽象  变量='{变量}' 函数式='{函数式}'")

        return ["抽象", 变量, Lambda式转列表(函数式)]
    
    # 情况 3: 应用 (M N)
    elif 当前Lambda式[0] == "(" and 当前Lambda式[-1] == ")":
        括号数差 = 0
        for i in range(1, len(当前Lambda式)-1):
            if 当前Lambda式[i] == "(":
                括号数差 += 1
            elif 当前Lambda式[i] == ")":
                括号数差 -= 1
            
            if 当前Lambda式[i] == " " and 括号数差 == 0:
                Left = 当前Lambda式[1:i]
                Right = 当前Lambda式[i+1:-1]
            
                print (f"L转列 应用  Left='{Left}', Right='{Right}',空格位置={i}")
                return ["应用", Lambda式转列表(Left), Lambda式转列表(Right)]
        
        else:
            raise ValueError(f"无法分割: {当前Lambda式}")

def 列表转Lambda式(当前列表):

    # 情况 1: 变量 (如 a, b, c)
    if 当前列表[0] == "变量":
        变量 = 当前列表[1]

        return 变量
    
    # 情况 2: Lambda 抽象 (λx.M)
    elif 当前列表[0] == "抽象":
        变量 = 当前列表[1]
        函数式 = 当前列表[2]
        print (f"列转L 准备处理 抽象函数式  {函数式}")

        函数式_L = 列表转Lambda式(函数式)
        Lambda式 = f"(λ{变量}.{函数式_L})"
        print (f"列转L 处理完毕 抽象  {Lambda式}")

        return Lambda式
    
    # 情况 3: 应用 (M N)
    elif 当前列表[0] == "应用":
        Left = 当前列表[1]
        print (f"列转L 准备处理 应用 Left  {Left}")
        Right = 当前列表[2]
        print (f"列转L 准备处理 应用 Right  {Right}")
        
        Left_L = 列表转Lambda式(Left)
        Right_L = 列表转Lambda式(Right)
        Lambda式 = f"({Left_L} {Right_L})"
        print (f"列转L 处理完毕 应用  {Lambda式}")

        return Lambda式

def 变量规范化(列表):
    
    绑定变量映射 = {}
    自由变量映射 = {}
    绑定变量序号 = 97
    自由变量序号 = 90

    def 规范化(当前列表,绑定变量映射):

        nonlocal 自由变量映射

        nonlocal 绑定变量序号
        nonlocal 自由变量序号

        # 情况 1: 变量 (如 a, b, c)
        if 当前列表[0] == "变量":
            变量 = 当前列表[1]

            if 变量 in 绑定变量映射:
                print (f"变量映射 绑定  {变量} → {绑定变量映射[变量]}")
                当前列表[1] = 绑定变量映射[变量]
            
            elif 变量 in 自由变量映射:
                print (f"变量映射 自由  {变量} → {自由变量映射[变量]}")
                当前列表[1] = 自由变量映射[变量]
            
            else:
                print (f"添加 自由  {变量} → {自由变量序号}")
                当前列表[1] = 自由变量映射[变量] = 自由变量序号
                自由变量序号 -= 1
            
            return 当前列表
        
        # 情况 2: Lambda 抽象 (λx.M)
        elif 当前列表[0] == "抽象":
            变量 = 当前列表[1]
            函数式 = 当前列表[2]
            print (f"添加 绑定  {变量} → {绑定变量序号}")
            print (f"准备处理  {当前列表[2]}")

            #  添加一对绑定变量映射, 用新的绑定变量字典映射 处理函数式 后返回整体
            新绑定变量映射 = 绑定变量映射.copy()
            当前列表[1] = 新绑定变量映射[变量] = 绑定变量序号
            绑定变量序号 += 1
            当前列表[2] = 规范化(函数式,新绑定变量映射)
            print (f"处理完毕 抽象  {当前列表}")
            
            return 当前列表
        
        # 情况 3: 应用 (M N)
        elif 当前列表[0] == "应用":
            Left = 当前列表[1]
            Right = 当前列表[2]
            print (f"准备处理 Left  {Left}")
            print (f"准备处理 Right  {Right}")

            当前列表[1] = 规范化(Left,绑定变量映射)
            当前列表[2] = 规范化(Right,绑定变量映射)
            print (f"处理完毕 应用  {当前列表}")

            return 当前列表

    def 数字转规范化变量(当前列表):

        # 情况 1: 变量 (如 a, b, c)
        if 当前列表[0] == "变量":
            当前列表[1] = chr(当前列表[1])
            return 当前列表
        
        # 情况 2: Lambda 抽象 (λx.M)
        elif 当前列表[0] == "抽象":
            当前列表[1] = chr(当前列表[1])
            当前列表[2] = 数字转规范化变量(当前列表[2])
            return 当前列表
        
        # 情况 3: 应用 (M N)
        elif 当前列表[0] == "应用":
            当前列表[1] = 数字转规范化变量(当前列表[1])
            当前列表[2] = 数字转规范化变量(当前列表[2])
            return 当前列表

    数字列表 = 规范化(列表,绑定变量映射)
    规范化列表 = 数字转规范化变量(数字列表)
    return 规范化列表

def 统计规约变量(列表):
    
    当前规约变量列表 = []

    def 寻找规约变量(当前列表):

        nonlocal 当前规约变量列表
       
        # 情况 2: Lambda 抽象 (λx.M)
        if 当前列表[0] == "抽象":
            函数式 = 当前列表[2]

            寻找规约变量(函数式)

        # 情况 3: 应用 (M N)
        elif 当前列表[0] == "应用":
            Left = 当前列表[1]
            Right = 当前列表[2]

            if Left[0] == "抽象":
                变量 = Left[1]
                当前规约变量列表.append(变量)
                print (f"找到规约式  {当前列表}")
                print (f"找到规约变量  {变量}")
            
            寻找规约变量(Left)
            寻找规约变量(Right)
    
    寻找规约变量(列表)
    return 当前规约变量列表

def 规约(列表,规约点):

    规约变量列表 = []  

    def 规约化(当前列表):

        nonlocal 规约变量列表
        nonlocal 规约点

        # 情况 1: 变量 (如 a, b, c)
        if 当前列表[0] == "变量":
            
            return 当前列表
        
        # 情况 2: Lambda 抽象 (λx.M)
        elif 当前列表[0] == "抽象":

            当前列表[2] = 规约化(当前列表[2])
            
            return 当前列表
        
        # 情况 3: 应用 (M N)
        elif 当前列表[0] == "应用":
            Left = 当前列表[1]
            Right = 当前列表[2]
            
            if Left[0] == "抽象":
                变量 = Left[1]
                规约变量列表.append(变量)
                print (f"找到规约式  {当前列表}")
                print (f"找到规约变量  {变量}")
            
            if Left[0] == "抽象" and len(规约变量列表) == 规约点+1 :
                规约后函数式 = 规约操作(当前列表)

                return 规约后函数式

            else:
                当前列表[1] = 规约化(Left)
                当前列表[2] = 规约化(Right)

                return 当前列表
    
    def 规约操作(列表):

        Left = 列表[1]
        Right = 列表[2]
        规约变量 = Left[1]
        函数式 = Left[2]

        def 遍历函数式(当前列表):

            nonlocal 规约变量
            nonlocal Right

            # 情况 1: 变量 (如 a, b, c)
            if 当前列表[0] == "变量":

                if 当前列表[1] == 规约变量:
                    return Right
                
                else:
                    return 当前列表
            
            # 情况 2: Lambda 抽象 (λx.M)
            elif 当前列表[0] == "抽象":
                
                当前列表[2] = 遍历函数式(当前列表[2])
                
                return 当前列表
            
            # 情况 3: 应用 (M N)
            elif 当前列表[0] == "应用":

                当前列表[1] = 遍历函数式(当前列表[1])
                当前列表[2] = 遍历函数式(当前列表[2])

                return 当前列表
        
        return 遍历函数式(函数式)


    规约后列表 = 规约化(列表)
    return 规约后列表

def 创建所有按钮():
    
    def 输入输出(输入, 输出):
        
        # 启用显示屏的编辑, 插入新字符串, 滚动, 恢复只读
        显示屏.config(state="normal")
        显示屏.insert("end", 输入 + "\n")
        显示屏.see("end")
        显示屏.config(state="disabled")

        # 清空输入框并插入新字符串
        输入框.delete("1.0", "end")
        输入框.insert("1.0", str(输出))

    def 创建规约点按钮():
        global 规约变量列表
        
        # 清除按钮行1中的所有现有按钮
        for 按钮 in 按钮行1.winfo_children():
            按钮.destroy()
        
        规约标签 = ttk.Label(按钮行1, text="进行beta规约: ")
        规约标签.pack(side="left", padx=(0, 5))  # 放在 [按钮行1] 1
        
        # 为规约变量列表中的每个变量创建按钮
        for i, 变量 in enumerate(规约变量列表):

            def 按钮动作(规约点=i):  # 使用默认参数捕获当前i的值

                print(f"规约点设置为: {规约点}")

                输入 = 输入框.get("1.0", "end-1c")
                if 输入[0] == "(":
                    输出 = 列表转Lambda式(规约(变量规范化(Lambda式转列表(输入)), 规约点))
                   
                if 输入[0] == "[":
                    输出 = 规约(变量规范化(ast.literal_eval(输入)), 规约点)
                
                输入输出(输入, 输出)
                统计规约点()
                
            
            button = ttk.Button(按钮行1, text=f"(λ{变量}. )", command=按钮动作)
            button.pack(side="left", padx=2)  # 水平排列按钮

    def 统计规约点():
        global 规约变量列表
        输入 = 输入框.get("1.0", "end-1c")
        if 输入[0] == "(":
            规约变量列表 = 统计规约变量(Lambda式转列表(输入))
                   
        if 输入[0] == "[":
            规约变量列表 = 统计规约变量(ast.literal_eval(输入))
        
        print("规约变量列表:", 规约变量列表)
        创建规约点按钮()
    
    def 规范化():
        输入 = 输入框.get("1.0", "end-1c")
        if 输入[0] == "(":
            输出 = 列表转Lambda式(变量规范化(Lambda式转列表(输入)))
                   
        if 输入[0] == "[":
            输出 = (变量规范化(ast.literal_eval(输入)))

        输入输出(输入, 输出)

    def 转换():
        输入 = 输入框.get("1.0", "end-1c")
        if 输入[0] == "(":
            输出 = Lambda式转列表(输入)
                   
        if 输入[0] == "[":
            输出 = 列表转Lambda式(ast.literal_eval(输入))

        输入输出(输入, 输出)

    规约标签 = ttk.Label(按钮行1, text="进行beta规约: ")
    规约标签.pack(side="left", padx=(0, 5))  # 放在 [按钮行1] 1

    统计按钮 = ttk.Button(按钮行2, text="统计规约点", command=统计规约点)
    统计按钮.pack(side="right", padx=5)  # 放在 [按钮行2] 3

    规范化按钮 = ttk.Button(按钮行2, text="规范化", command=规范化)
    规范化按钮.pack(side="right", padx=5)  # 放在 [按钮行2] 2

    转换按钮 = ttk.Button(按钮行2, text="转换", command=转换)
    转换按钮.pack(side="right", padx=5)  # 放在 [按钮行2] 1



主窗口, 主框架, 显示屏, 输入框, 按钮行1, 按钮行2 = 创建主界面()
创建所有按钮()
输入框.insert("1.0", "(((λm.(λn.(λf.(λx.((m f) ((n f) x)))))) (((λm.(λn.(λf.(m (n f))))) (λf.(λx.(f (f x))))) (λf.(λx.(f (f (f x))))))) (λf.(λx.(f x))))")
#test_expr2 = "((λa.(λb.(b ((a a) b)))) (λc.(λd.(c d))))"


# 测试用例
if __name__ == "__main__":
    # 启动主事件循环
    用前须知()
    主窗口.mainloop()


    