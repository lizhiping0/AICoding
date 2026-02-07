import sqlite3
import os

db_path = 'badminton_tournament.db'
sql_file = 'create_tables.sql'

def init_database():
    # 检查数据库文件是否存在
    if os.path.exists(db_path):
        print(f"数据库文件 {db_path} 已存在，跳过初始化")
        return
    
    # 连接到SQLite数据库（如果不存在则创建）
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # 读取SQL文件
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql_script = f.read()
        
        # 执行SQL脚本
        cursor.executescript(sql_script)
        conn.commit()
        print(f"数据库 {db_path} 初始化成功")
        
        # 验证表结构
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print("创建的表：")
        for table in tables:
            print(f"- {table[0]}")
            
    except Exception as e:
        print(f"初始化数据库时出错：{e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    init_database()
