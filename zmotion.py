# zmotion的python封装库

import platform
import ctypes
# import time


################################调用zmotion运动库################################################   
# 运行环境判断
systype = platform.system()
if systype == 'Windows':
    if platform.architecture()[0] == '64bit':
        zauxdll = ctypes.WinDLL('./zauxdll.dll')
        print('Windows x64')
    else:
        zauxdll = ctypes.WinDLL('./zauxdll.dll')
        print('Windows x86')
elif systype == 'Darwin':
    zmcdll = ctypes.CDLL('./zmotion.dylib')
    print("macOS")
elif systype == 'Linux':
    zmcdll = ctypes.CDLL('./libbzmotion.so')
    print("Linux")
else:
    print("OS Not Supported!!")

################################zmotion运动库################################################   
class ZMCWrapper:

    # 初始化参数
    def __init__(self):
        self.handle = ctypes.c_void_p()
        self.sys_ip = ""
        self.sys_info = ""
        self.is_connected = False

    ################################控制器连接################################################
    def connect(self, ip, console=[]):
        if self.handle.value is not None:
            self.disconnect()
        ip_bytes = ip.encode('utf-8')
        p_ip = ctypes.c_char_p(ip_bytes)
        print("Connecting to", ip, "...")
        ret = zauxdll.ZAux_OpenEth(p_ip, ctypes.pointer(self.handle))
        msg = "Connected"
        if ret == 0:
            msg = ip + " Connected"
            self.sys_ip = ip
            self.is_connected = True
        else:
            msg = "Connection Failed, Error " + str(ret)
            self.is_connected = False
        console.append(msg)
        console.append(self.sys_info)
        return ret

    # 断开连接
    def disconnect(self):
        ret = zauxdll.ZAux_Close(self.handle)
        print("Disconnected!!!")
        self.is_connected = False
        return ret

###############################轴参数设置################################################
    # 设置轴类型
    def set_atype(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_SetAtype(self.handle, iaxis, iValue)
        if ret == 0:
            pass
            # print("Set Axis (", iaxis, ") Atype:", iValue)
        else:
            print("Set Axis (", iaxis, ") Atype fail!")
        return ret

    # 设置脉冲当量
    def set_units(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_SetUnits(self.handle, iaxis, ctypes.c_float(iValue))
        if ret == 0:
            pass
            # print("Set Axis (", iaxis, ") Units:", iValue)
        else:
            print("Set Axis (", iaxis, ") Units fail!")
        return ret

    # 设置轴加速度
    def set_accel(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_SetAccel(self.handle, iaxis, ctypes.c_float(iValue))
        if ret == 0:
            pass
            # print("Set Axis (", iaxis, ") Accel:", iValue)
        else:
            print("Set Accel (", iaxis, ") Accel fail!")
        return ret

    # 设置轴减速度
    def set_decel(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_SetDecel(self.handle, iaxis, ctypes.c_float(iValue))
        if ret == 0:
            pass
            # print("Set Axis (", iaxis, ") Decel:", iValue)
        else:
            print("Set Axis (", iaxis, ") Decel fail!")
        return ret

    # 设置轴运行速度
    def set_speed(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_SetSpeed(self.handle, iaxis, ctypes.c_float(iValue))
        if ret == 0:
            pass
            # print("Set Axis (", iaxis, ") Speed:", iValue)
        else:
            print("Set Axis (", iaxis, ") Speed fail!")
        return ret

###############################轴参数读取################################################
    # 读取轴类型
    def get_atype(self, iaxis):
        iValue = (ctypes.c_int)()
        ret = zauxdll.ZAux_Direct_GetAtype(self.handle, iaxis, ctypes.byref(iValue))
        if ret == 0:
            print("Get Axis (", iaxis, ") Atype:", iValue.value)
        else:
            print("Get Axis (", iaxis, ") Atype fail!")
        return ret

    # 读取轴脉冲当量
    def get_untis(self, iaxis):
        iValue = (ctypes.c_float)()
        ret = zauxdll.ZAux_Direct_GetUnits(self.handle, iaxis, ctypes.byref(iValue))
        if ret == 0:
            print("Get Axis (", iaxis, ") Units:", iValue.value)
        else:
            print("Get Axis (", iaxis, ") Units fail!")
        return ret

     # 读取轴加速度
    def get_accel(self, iaxis):
        iValue = (ctypes.c_float)()
        ret = zauxdll.ZAux_Direct_GetAccel(self.handle, iaxis, ctypes.byref(iValue))
        if ret == 0:
            print("Get Axis (", iaxis, ") Accel:",  iValue.value)
        else:
            print("Get Axis (", iaxis, ") Accel fail!")
        return ret

    # 读取轴减速度
    def get_decel(self, iaxis):
        iValue = (ctypes.c_float)()
        ret = zauxdll.ZAux_Direct_GetDecel(self.handle, iaxis, ctypes.byref(iValue))
        if ret == 0:
            print("Get Axis (", iaxis, ") Decel:",  iValue.value)
        else:
            print("Get Axis (", iaxis, ") Decel fail!")
        return ret

    # 读取轴运行速度
    def get_speed(self, iaxis):
        iValue = (ctypes.c_float)()
        ret = zauxdll.ZAux_Direct_GetSpeed(self.handle, iaxis, ctypes.byref(iValue))
        if ret == 0:
            # print("Get Axis (", iaxis, ") Speed:",  iValue.value)
            pass
        else:
            print("Get Axis (", iaxis, ") Speed fail!")
        return iValue.value
###########################################二次封装####################################################################
    def axis_setting(self, iaxis, atype, units, speed, accel=500, decel=500):
        # 设置轴参数
        # print("当前轴号为",iaxis)
        self.set_atype(iaxis, atype)
        self.set_units(iaxis, units)
        self.set_speed(iaxis, speed)
        self.set_accel(iaxis, accel)
        self.set_decel(iaxis, decel)

    def axis_getting(self, iaxis):
        # 获取轴参数
        # print("当前轴号为",iaxis)
        self.get_atype(iaxis)
        self.get_untis(iaxis)
        self.get_speed(iaxis)
        self.get_accel(iaxis)
        self.get_decel(iaxis)

###############################运动调用####################################################
    # 相对运动
    def ZAux_Direct_Single_Move(self, iaxis, iValue):
        ret = zauxdll.ZAux_Direct_Single_Move(self.handle, iaxis, ctypes.c_float(iValue))
        if ret == 0:
            pass
            # print("Axis (", iaxis, ") Move:", iValue)
        else:
            print("Axis (", iaxis, ") Move Fail")
        return ret

    # 持续运动
    def ZAux_Direct_Single_Vmove(self, iaxis, idir):
        ret = zauxdll.ZAux_Direct_Single_Vmove(self.handle, iaxis, idir)
        if ret == 0:
            print("axis (", iaxis, ")Vmoving!")
        else:
            print("Vmoving fail!")
        return ret
    # 绝对运动
    def ZAux_Direct_Single_MoveAbs(self, iaxis, fdistance):
        ret=zauxdll.ZAux_Direct_Single_MoveAbs(self.handle,  iaxis, ctypes.c_float(fdistance))
        if ret==0:
            pass
            # print("axis (", iaxis, ")MoveAbs !",fdistance)
        else:
            print("MoveAbs fail!")
        return ret
    # 停止运动
    def ZAux_Direct_Single_Cancel(self, iaxis, iValue=0):
        ret = zauxdll.ZAux_Direct_Single_Cancel(self.handle, iaxis, iValue)
        # # if ret == 0:
        # #     print("Axis (", iaxis, ") Stop:", iValue)
        # # else:
        # #     print("Axis (", iaxis, ") Stop Fail")
        return ret
############################################################################################################################
    def GetDpos(self, iaxis):
    # 获取当前位置
        #int32 __stdcall ZAux_Direct_GetDpos(ZMC_HANDLE handle, int iaxis, float *pfValue)
        fValue = (ctypes.c_float)()
        zauxdll.ZAux_Direct_GetDpos(self.handle, iaxis, ctypes.byref(fValue))
        return fValue.value
###############输入口：设置反转、查询是否反转、读取状态#############################################################################################################
    #设置反转
    def set_invert_in(self, ionum, bifInvert):#0-常开 1-常闭
        ret = zauxdll.ZAux_Direct_SetInvertIn(self.handle, ionum, bifInvert)
        return ret
    #查询是否反转
    def ZAux_Direct_GetInvertIn(self, ionum, piValue):
        # int32 __stdcall ZAux_Direct_GetInvertIn(ZMC_HANDLE handle, int ionum, int * piValue)
        ret = zauxdll.ZAux_Direct_GetInvertIn(self.handle, ionum, piValue)
    #读取输入口状态
    def ZAux_Direct_GetIn(self, ionum):
        # int32 __stdcall ZAux_Direct_GetIn(ZMC_HANDLE handle, int ionum ,uint32 *piValue)
        iValue=(ctypes.c_uint32)()
        ret = zauxdll.ZAux_Direct_GetIn(self.handle, ionum, ctypes.byref(iValue))
        return iValue.value
    def ZAux_Direct_SetDpos(self, iaxis, fValue):
        # ZAux_Direct_SetDpos(ZMC_HANDLE handle, int iaxis, float fValue)
        ret = zauxdll.ZAux_Direct_SetDpos(self.handle, iaxis, fValue)
        # print("ZAux_Direct_SetDpos:", ret)