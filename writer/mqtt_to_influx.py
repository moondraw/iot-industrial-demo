# mqtt_to_influx.py - 增强调试版
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point, WriteOptions
from influxdb_client.client.write_api import SYNCHRONOUS
import json
import time

# === 配置 ===
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/plc/metrics"

INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = "my-super-secret-token"
INFLUX_ORG = "iot-org"
INFLUX_BUCKET = "iot-data"

# 初始化 InfluxDB 客户端
try:
    influx_client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
    write_api = influx_client.write_api(write_options=SYNCHRONOUS)  # 同步写入，便于调试
    print("✅ 成功连接到 InfluxDB")
except Exception as e:
    print(f"❌ 无法连接 InfluxDB: {e}")
    exit(1)

# MQTT 回调函数
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ MQTT 连接成功")
        client.subscribe(MQTT_TOPIC)
        print(f"📌 已订阅主题: {MQTT_TOPIC}")
    else:
        print(f"❌ MQTT 连接失败，返回码: {rc}")

def on_message(client, userdata, msg):
    print(f"📨 收到消息 | 主题: {msg.topic} | 长度: {len(msg.payload)} 字节")  # 调试信息
    try:
        payload = json.loads(msg.payload.decode('utf-8'))
        print(f"📦 解析成功: {payload}")

        # 构造数据点
        point = (
            Point("plc_metrics")
            .tag("device_id", payload["device_id"])
            .field("temperature", float(payload["temperature"]))
            .field("pressure", float(payload["pressure"]))
            .field("running", int(payload["running"]))
            .time(int(payload["timestamp"]) * 1_000_000_000)  # 秒 → 纳秒
        )

        # 写入 InfluxDB
        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
        print(f"✅ 成功写入 InfluxDB: {payload}")

    except json.JSONDecodeError as e:
        print(f"❌ JSON 解析失败: {e}, 原始消息: {msg.payload}")
    except KeyError as e:
        print(f"❌ 缺少字段: {e}")
    except Exception as e:
        print(f"❌ 写入失败: {e}")

def main():
    # 创建 MQTT 客户端
    client = mqtt.Client(client_id="influxdb-writer-001")  # 加唯一 ID 避免冲突
    client.on_connect = on_connect
    client.on_message = on_message

    # 连接并开始循环
    try:
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        print("📡 正在连接 MQTT Broker...")
        client.loop_forever()
    except KeyboardInterrupt:
        print("\n👋 用户中断，正在退出...")
    except Exception as e:
        print(f"❌ MQTT 连接异常: {e}")
    finally:
        influx_client.close()

if __name__ == "__main__":
    main()

