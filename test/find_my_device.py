from opcua import Client

def find_nodes_in_namespace(client, target_ns):
    print(f"🔍 搜索命名空间 {target_ns} 中的节点...\n")
    
    root = client.get_root_node()
    all_nodes = root.get_children(recurse=True)  # 递归获取所有子节点

    found = False
    for node in all_nodes:
        try:
            node_id = node.nodeid
            if node_id.NamespaceIndex != target_ns:
                continue

            name = node.get_browse_name()
            display_name = node.get_display_name().Text
            value = "N/A"
            try:
                value = node.get_value()
                if isinstance(value, float):
                    value = round(float(value), 2)
            except:
                pass

            print(f"✅ 找到节点: {name} | 显示名: {display_name} | 值: {value} | NodeID: {node_id}")
            found = True
        except Exception as e:
            continue

    if not found:
        print(f"❌ 在命名空间 ns={target_ns} 中未找到任何节点")

if __name__ == "__main__":
    client = Client("opc.tcp://localhost:4840/freeopcua/server/")
    try:
        client.connect()
        print("✅ 成功连接到 OPC UA Server\n")

        # 👇 这里填你注册设备时用的命名空间索引（通常是 1）
        find_nodes_in_namespace(client, target_ns=1)

    finally:
        client.disconnect()
