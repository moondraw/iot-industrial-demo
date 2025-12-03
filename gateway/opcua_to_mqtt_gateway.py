# opcua_to_mqtt_gateway.py - 完整可运行版
from opcua import Client
import paho.mqtt.client as mqtt
import json
import time

# === 配置 ===
OPC_UA_ENDPOINT = "opc.tcp://localhost:4840/freeopcua/server/"
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/plc/metrics"


def get_node_safely(client, path_list):
    """
    安全地通过路径查找 OPC UA 节点
    :param client: OPC UA 客户端
    :param path_list: 路径列表，如 ["0:Objects", "2:PLC_Device", "2:Temperature"]
    :return: 节点对象或 None
    """
    root = client.get_root_node()
    try:
        return root.get_child(path_list)
    except Exception as e:
        print(f"❌ 找不到节点 {' -> '.join(path_list)}: {e}")
        return None


def main():
    # 初始化 MQTT 客户端
    mqtt_client = mqtt.Client()
    try:
        mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
        mqtt_client.loop_start()
        print("✅ MQTT 客户端已启动")
    except Exception as e:
        print(f"❌ 无法连接到 MQTT Broker: {e}")
        return

    # 连接 OPC UA 服务器
    client = Client(OPC_UA_ENDPOINT)
    try:
        client.connect()
        print("✅ 已连接到 OPC UA 服务器")

        # 使用路径安全查找节点（关键！命名空间是 ns=2）
        temp_node = get_node_safely(client, ["0:Objects", "2:PLC_Device", "2:Temperature"])
        press_node = get_node_safely(client, ["0:Objects", "2:PLC_Device", "2:Pressure"])
        status_node = get_node_safely(client, ["0:Objects", "2:PLC_Device", "2:Running"])

        # 检查是否全部找到
        if not all([temp_node, press_node, status_node]):
            print("🛑 至少有一个节点未找到，请检查服务器结构和命名空间！")
            return

        print("📡 开始采集数据并发布到 MQTT...")

        counter = 0
        while True:
            try:
                data = {
                    "device_id": "plc-001",
                    "timestamp": int(time.time()),
                    "counter": counter,
                    "temperature": round(temp_node.get_value(), 2),
                    "pressure": round(press_node.get_value(), 2),
                    "running": bool(status_node.get_value())
                }
                payload = json.dumps(data)
                result = mqtt_client.publish(MQTT_TOPIC, payload)

                if result.rc == 0:
                    print(f"📤 发送成功 #{counter}: {payload}")
                else:
                    print(f"⚠️  MQTT 发布失败: {result.rc}")

                counter += 1
                time.sleep(5)

            except KeyboardInterrupt:
                print("\n👋 用户中断，正在退出...")
                break
            except Exception as e:
                print(f"❌ 数据读取异常: {e}")
                time.sleep(5)  # 避免快速崩溃重试

    except Exception as e:
        print(f"❌ OPC UA 连接失败: {e}")
    finally:
        client.disconnect()
        mqtt_client.loop_stop()
        mqtt_client.disconnect()
        print("🛑 所有连接已关闭")


if __name__ == "__main__":
    main()

