步进电机驱动

步距角1.8度

驱动器400细分

一圈就是400脉冲


脉冲当量为指定每单位发送的脉冲数，支持5位小数精度。
一般设为电机走1mm或1°的所需脉冲数。

假设电机U=400脉冲转一圈，那么电机转1°对应的UNITS：U/360=400/360，
此时MOVE(1)指令的含义为电机转1°。
此时MOVE(180)指令的含义为电机转180度。


conda创建环境
conda create -n py37 python=3.7

conda查看环境列表   
conda env list

conda切换环境
conda activate octaxes2

conda删除环境
conda remove --name py37 --all



try:
    # 这是需要被监控的代码块，可能会抛出异常
    pass
except ExceptionType1:
    # 当捕获到 ExceptionType1 类型的异常时，执行此代码块
    pass
except ExceptionType2 as e:
    # 捕获 ExceptionType2 类型的异常，并把异常对象赋值给变量 e
    pass
finally:
    # 不管有没有异常发生，也不管异常是否被捕获，此代码块都会被执行
    pass
