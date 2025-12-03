# browse_opcua_tree.py（独立脚本，专门用来查看结构）
from opcua import Client

def browse_children(node, level=0):
    indent = "  " * level
    try:
        # 获取当前节点的名字
        name = node.get_browse_name()
        print(f"{indent}├─ {name} (NodeID: {node.nodeid})")

        # 获取所有子节点
        children = node.get_children()
        for child in children:
            browse_children(child, level + 1)
    except Exception as e:
        print(f"{indent}└─ [Error: {e}]")

if __name__ == "__main__":
    client = Client("opc.tcp://localhost:4840/freeopcua/server/")
    try:
        client.connect()
        print("✅ 连接到 OPC UA Server\n")
        print("🔍 正在浏览对象树...\n")

        # 从根节点开始遍历
        root = client.get_root_node()
        browse_children(root)

    finally:
        client.disconnect()

