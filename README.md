# iot-industrial-demo

一个基于云原生技术的轻量级工业物联网（IIoT）演示系统，实现从模拟 PLC 到云端可视化监控的全链路打通。

## 🎯 功能目标

- 模拟工业设备（PLC）通过 OPC UA 提供数据；
- 边缘网关采集并转为 MQTT 消息；
- 使用 EMQX 作为消息中间件；
- 数据持久化到 InfluxDB；
- Grafana 实时监控仪表盘。

## 🛠 技术栈

| 层级 | 技术 |
|------|------|
| 协议 | OPC UA, MQTT |
| 消息中间件 | EMQX |
| 时序数据库 | InfluxDB 2.x |
| 可视化 | Grafana |
| 部署 | Docker Compose |

## 🚀 快速启动

### 1. 启动核心服务
```bash
docker-compose up -d

PC UA 模拟服务器（宿主机运行）
cd opcua-server
python3 opcua_server.py
3. 运行协议转换网关（宿主机运行）
cd gateway
python3 opcua_to_mqtt_gateway.py
4. 查看数据
EMQX 控制台: http://localhost:18083 (admin/public)
Grafana: http://localhost:3000 (admin/admin)
导入 grafana-dashboard.json 查看仪表盘
📊 仪表盘功能
温度 & 压力 实时趋势曲线
当前温度 / 压力 数字卡片
设备运行状态（绿色/红色）
🌐 网络说明
容器间通信使用服务名（如 http://influxdb:8086）
外部访问使用宿主机 IP + 映射端口
📂 项目结构
详见根目录。

📝 学习价值
适用于：

工业自动化工程师转型 IoT
学习云原生边缘计算
准备技术面试作品集
Built with ❤️ for industrial digitalization.


---

