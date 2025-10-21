#!/usr/bin/env python3
"""
测试Neo4j连接的简单脚本
"""

from neo4j import GraphDatabase

# Neo4j连接配置
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "11111111"

def test_neo4j_connection():
    """测试Neo4j连接"""
    try:
        # 创建驱动程序实例
        driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
        
        # 测试连接
        with driver.session() as session:
            result = session.run("RETURN 'Hello, Neo4j!' as message")
            record = result.single()
            print(f"连接成功: {record['message']}")
            
            # 显示数据库信息
            result = session.run("SHOW DATABASES")
            print("\n数据库信息:")
            for record in result:
                print(f"- {record['name']}: {record['currentStatus']}")
        
        # 关闭驱动程序
        driver.close()
        print("\n连接测试完成!")
        return True
        
    except Exception as e:
        print(f"连接失败: {e}")
        return False

if __name__ == "__main__":
    test_neo4j_connection()