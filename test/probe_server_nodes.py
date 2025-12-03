# probe_server_nodes.py
from opcua import Client

def main():
    client = Client("opc.tcp://localhost:4840/freeopcua/server/")
    try:
        client.connect()
        print("✅ 连接到 OPC UA Server")

        # 获取 Objects 下的所有子节点
        objects = client.get_objects_node()
        children = objects.get_children()

        print("\n🔍 Objects 节点下的所有子项：")
        for child in children:
            name = child.get_browse_name()
            nodeid = child.nodeid
            print(f"  ├─ {name} → {nodeid}")

            # 再打印它的子节点（比如 Temperature 等）
            try:
                sub_children = child.get_children()
                for var in sub_children:
                    var_name = var.get_browse_name()
                    var_nodeid = var.nodeid
                    try:
                        value = var.get_value()
                        print(f"  │     └─ {var_name} → {var_nodeid} = {value}")
                    except:
                        print(f"  │     └─ {var_name} → {var_nodeid}")
            except:
                pass

    finally:
        client.disconnect()

if __name__ == "__main__":
    main()

