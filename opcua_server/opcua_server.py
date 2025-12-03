# opcua_server.py
from opcua import Server
import time
import random

if __name__ == "__main__":
    # 创建 OPC UA 服务器
    server = Server()
    server.set_endpoint("opc.tcp://0.0.0.0:4840/freeopcua/server/")

    # 设置命名空间
    uri = "http://example.com/iot"
    idx = server.register_namespace(uri)

    # 获取 Objects 节点
    objects = server.get_objects_node()
    obj = objects.add_object(idx, "PLC_Device")

    # 添加变量：温度、压力、状态
    temp = obj.add_variable(idx, "Temperature", 25.0)
    pressure = obj.add_variable(idx, "Pressure", 100.0)
    status = obj.add_variable(idx, "Running", True)

    # 允许客户端写入（可选）
    temp.set_writable()
    pressure.set_writable()
    status.set_writable()

    server.start()
    print("✅ OPC UA 服务器启动在 opc.tcp://localhost:4840")
    print("   模拟设备: Temperature, Pressure, Running")

    try:
        while True:
            # 模拟数据变化（像真实传感器）
            new_temp = 20 + random.uniform(-2, 5)
            new_pressure = 100 + random.uniform(-10, 10)
            temp.set_value(new_temp)
            pressure.set_value(new_pressure)
            time.sleep(2)
    except KeyboardInterrupt:
        server.stop()
        print("\n🛑 OPC UA 服务器已停止")

