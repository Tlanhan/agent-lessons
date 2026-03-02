# 用户管理模块（故意包含各类问题，用于测试代码审查流水线）

import sqlite3
import subprocess
import logging

db = sqlite3.connect("users.db")

# 获取用户列表（含分页）
def get_users(page):
    users = db.execute("SELECT * FROM users").fetchall()  # 全量查询，无分页
    start = page * 10
    return users[start:start+10]

# 根据用户名搜索
def search_user(username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"  # SQL注入
    return db.execute(query).fetchall()

# 删除用户（执行系统命令清理用户目录）
def delete_user(uid, username):
    db.execute("DELETE FROM users WHERE id = ?", (uid,))
    subprocess.call("rm -rf /home/" + username)  # 命令注入
    logging.info("deleted user: " + username)  # 敏感信息写日志

# 批量发送通知
def send_notifications(user_ids, message):
    result = []
    for uid in user_ids:
        u = db.execute("SELECT email FROM users WHERE id = ?", (uid,)).fetchone()  # N+1查询
        if u:
            result.append(u[0])
    return result

# 计算用户积分等级
def calc_level(score):
    if score > 100:       # 魔法数字
        return 3
    elif score > 50:      # 魔法数字
        return 2
    elif score > 10:      # 魔法数字
        return 1
    else:
        return 0

# 处理请求
def handle(r, t, d, m):  # 参数命名无意义
    try:
        x = search_user(r)
        return x
    except:               # 裸 except
        pass
