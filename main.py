import time
import datetime
import math

from zmotion import ZMCWrapper


def main():
################################功能使用######################################################    
    #实例化运动卡
    zaux = ZMCWrapper()
    # 连接控制器ip   默认192.168.0.11
    zaux.connect("192.168.0.11")
    #打印回传的句柄
    print(zaux.handle)


######################运动卡简易测试####################################


    axis_num0 =0#左边驱动器轴号，右边板卡轴号
    axis_num1 =1#
    axis_num2 =2#
    axis_num3 =3#
    axis_num4 =4#
    axis_num5 =5#
    axis_num6 =6#
    axis_num7 =7#


    #设置默认的速度和脉冲当量
    uints =200
    v=5

    zaux.axis_setting(axis_num0 , 7, uints ,v)
    zaux.axis_setting(axis_num1 , 7, uints ,v)
    zaux.axis_setting(axis_num2 , 7, uints ,v)
    zaux.axis_setting(axis_num3 , 7, uints ,v)
    zaux.axis_setting(axis_num4 , 7, uints ,v)
    zaux.axis_setting(axis_num5 , 7, uints ,v)
    zaux.axis_setting(axis_num6 , 7, uints ,v)
    zaux.axis_setting(axis_num7 , 7, uints ,v)


    # zaux.ZAux_Direct_Single_Move(axis_num0,1)
    # zaux.ZAux_Direct_Single_Move(axis_num1,1)
    # zaux.ZAux_Direct_Single_Move(axis_num2,1)
    # zaux.ZAux_Direct_Single_Move(axis_num3,1)
    # zaux.ZAux_Direct_Single_Move(axis_num4,1)
    # zaux.ZAux_Direct_Single_Move(axis_num5,1)
    # time.sleep(3)#等待运动运行结束3s

    # zaux.ZAux_Direct_Single_Cancel(axis_num0)
    # zaux.ZAux_Direct_Single_Cancel(axis_num3)

####################################################



    print(zaux.disconnect())

    print("程序已停止。")

if __name__ == "__main__":
    main()