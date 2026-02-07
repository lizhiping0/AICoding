from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)  # 允许跨域请求

db_path = 'badminton_tournament.db'

def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # 使查询结果可以通过列名访问
    return conn

# 初始化数据库
@app.route('/api/init', methods=['GET'])
def init_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 检查比赛项目是否已存在
        cursor.execute('SELECT COUNT(*) FROM match_event')
        count = cursor.fetchone()[0]
        
        if count == 0:
            # 插入默认比赛项目
            events = ['男子单打', '女子单打', '男子双打', '女子双打', '混合双打']
            for event in events:
                cursor.execute('INSERT INTO match_event (name) VALUES (?)', (event,))
            conn.commit()
            return jsonify({'success': True, 'message': '数据库初始化成功'})
        else:
            return jsonify({'success': True, 'message': '数据库已初始化'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'初始化失败: {str(e)}'})
    finally:
        conn.close()

# 健康检查
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'})

# 参赛队伍管理模块

# 部门管理

# 获取所有部门
@app.route('/api/departments', methods=['GET'])
def get_departments():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM department ORDER BY id')
        departments = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': departments})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取部门失败: {str(e)}'})
    finally:
        conn.close()

# 添加部门
@app.route('/api/departments', methods=['POST'])
def add_department():
    try:
        data = request.get_json()
        name = data.get('name')
        
        if not name:
            return jsonify({'success': False, 'message': '部门名称不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO department (name) VALUES (?)', (name,))
        conn.commit()
        
        # 获取新添加的部门
        cursor.execute('SELECT * FROM department WHERE id = ?', (cursor.lastrowid,))
        department = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': department})
    except Exception as e:
        return jsonify({'success': False, 'message': f'添加部门失败: {str(e)}'})
    finally:
        conn.close()

# 更新部门
@app.route('/api/departments/<int:id>', methods=['PUT'])
def update_department(id):
    try:
        data = request.get_json()
        name = data.get('name')
        
        if not name:
            return jsonify({'success': False, 'message': '部门名称不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE department SET name = ? WHERE id = ?', (name, id))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '部门不存在'})
        
        # 获取更新后的部门
        cursor.execute('SELECT * FROM department WHERE id = ?', (id,))
        department = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': department})
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新部门失败: {str(e)}'})
    finally:
        conn.close()

# 删除部门
@app.route('/api/departments/<int:id>', methods=['DELETE'])
def delete_department(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM department WHERE id = ?', (id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '部门不存在'})
        
        return jsonify({'success': True, 'message': '删除部门成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'删除部门失败: {str(e)}'})
    finally:
        conn.close()

# 队伍管理

# 获取所有队伍
@app.route('/api/teams', methods=['GET'])
def get_teams():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM team ORDER BY id')
        teams = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': teams})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取队伍失败: {str(e)}'})
    finally:
        conn.close()

# 添加队伍
@app.route('/api/teams', methods=['POST'])
def add_team():
    try:
        data = request.get_json()
        name = data.get('name')
        type = data.get('type')
        departments = data.get('departments', '[]')
        
        if not name or not type:
            return jsonify({'success': False, 'message': '队伍名称和类型不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO team (name, type, departments) VALUES (?, ?, ?)', 
                      (name, type, json.dumps(departments) if isinstance(departments, list) else departments))
        conn.commit()
        
        # 获取新添加的队伍
        cursor.execute('SELECT * FROM team WHERE id = ?', (cursor.lastrowid,))
        team = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': team})
    except Exception as e:
        return jsonify({'success': False, 'message': f'添加队伍失败: {str(e)}'})
    finally:
        conn.close()

# 更新队伍
@app.route('/api/teams/<int:id>', methods=['PUT'])
def update_team(id):
    try:
        data = request.get_json()
        name = data.get('name')
        type = data.get('type')
        departments = data.get('departments')
        
        if not name or not type:
            return jsonify({'success': False, 'message': '队伍名称和类型不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE team SET name = ?, type = ?, departments = ? WHERE id = ?', 
                      (name, type, json.dumps(departments) if isinstance(departments, list) else departments, id))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '队伍不存在'})
        
        # 获取更新后的队伍
        cursor.execute('SELECT * FROM team WHERE id = ?', (id,))
        team = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': team})
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新队伍失败: {str(e)}'})
    finally:
        conn.close()

# 删除队伍
@app.route('/api/teams/<int:id>', methods=['DELETE'])
def delete_team(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM team WHERE id = ?', (id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '队伍不存在'})
        
        return jsonify({'success': True, 'message': '删除队伍成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'删除队伍失败: {str(e)}'})
    finally:
        conn.close()

# 人员管理

# 获取所有人员
@app.route('/api/players', methods=['GET'])
def get_players():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM player ORDER BY id')
        players = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': players})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取人员失败: {str(e)}'})
    finally:
        conn.close()

# 添加人员
@app.route('/api/players', methods=['POST'])
def add_player():
    try:
        data = request.get_json()
        name = data.get('name')
        department_id = data.get('department_id')
        team_id = data.get('team_id')
        
        if not name:
            return jsonify({'success': False, 'message': '人员姓名不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO player (name, department_id, team_id) VALUES (?, ?, ?)', 
                      (name, department_id, team_id))
        conn.commit()
        
        # 获取新添加的人员
        cursor.execute('SELECT * FROM player WHERE id = ?', (cursor.lastrowid,))
        player = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': player})
    except Exception as e:
        return jsonify({'success': False, 'message': f'添加人员失败: {str(e)}'})
    finally:
        conn.close()

# 更新人员
@app.route('/api/players/<int:id>', methods=['PUT'])
def update_player(id):
    try:
        data = request.get_json()
        name = data.get('name')
        department_id = data.get('department_id')
        team_id = data.get('team_id')
        
        if not name:
            return jsonify({'success': False, 'message': '人员姓名不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE player SET name = ?, department_id = ?, team_id = ? WHERE id = ?', 
                      (name, department_id, team_id, id))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '人员不存在'})
        
        # 获取更新后的人员
        cursor.execute('SELECT * FROM player WHERE id = ?', (id,))
        player = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': player})
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新人员失败: {str(e)}'})
    finally:
        conn.close()

# 删除人员
@app.route('/api/players/<int:id>', methods=['DELETE'])
def delete_player(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM player WHERE id = ?', (id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '人员不存在'})
        
        return jsonify({'success': True, 'message': '删除人员成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'删除人员失败: {str(e)}'})
    finally:
        conn.close()

# 赛程安排模块

# 比赛项目管理

# 获取所有比赛项目
@app.route('/api/events', methods=['GET'])
def get_events():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM match_event ORDER BY id')
        events = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': events})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取比赛项目失败: {str(e)}'})
    finally:
        conn.close()

# 赛程管理

# 获取所有赛程
@app.route('/api/schedules', methods=['GET'])
def get_schedules():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM schedule ORDER BY id')
        schedules = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': schedules})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取赛程失败: {str(e)}'})
    finally:
        conn.close()

# 添加赛程
@app.route('/api/schedules', methods=['POST'])
def add_schedule():
    try:
        data = request.get_json()
        event_id = data.get('event_id')
        team1_id = data.get('team1_id')
        team2_id = data.get('team2_id')
        match_time = data.get('match_time')
        
        if not event_id or not team1_id or not team2_id:
            return jsonify({'success': False, 'message': '比赛项目和参赛队伍不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO schedule (event_id, team1_id, team2_id, match_time, status) VALUES (?, ?, ?, ?, ?)', 
                      (event_id, team1_id, team2_id, match_time, '未开始'))
        conn.commit()
        
        # 获取新添加的赛程
        cursor.execute('SELECT * FROM schedule WHERE id = ?', (cursor.lastrowid,))
        schedule = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': schedule})
    except Exception as e:
        return jsonify({'success': False, 'message': f'添加赛程失败: {str(e)}'})
    finally:
        conn.close()

# 更新赛程
@app.route('/api/schedules/<int:id>', methods=['PUT'])
def update_schedule(id):
    try:
        data = request.get_json()
        event_id = data.get('event_id')
        team1_id = data.get('team1_id')
        team2_id = data.get('team2_id')
        match_time = data.get('match_time')
        status = data.get('status')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 构建更新语句
        update_fields = []
        update_values = []
        
        if event_id is not None:
            update_fields.append('event_id = ?')
            update_values.append(event_id)
        if team1_id is not None:
            update_fields.append('team1_id = ?')
            update_values.append(team1_id)
        if team2_id is not None:
            update_fields.append('team2_id = ?')
            update_values.append(team2_id)
        if match_time is not None:
            update_fields.append('match_time = ?')
            update_values.append(match_time)
        if status is not None:
            update_fields.append('status = ?')
            update_values.append(status)
        
        if not update_fields:
            return jsonify({'success': False, 'message': '没有要更新的字段'})
        
        update_values.append(id)
        sql = f'UPDATE schedule SET {" , ".join(update_fields)} WHERE id = ?'
        cursor.execute(sql, update_values)
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '赛程不存在'})
        
        # 获取更新后的赛程
        cursor.execute('SELECT * FROM schedule WHERE id = ?', (id,))
        schedule = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': schedule})
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新赛程失败: {str(e)}'})
    finally:
        conn.close()

# 删除赛程
@app.route('/api/schedules/<int:id>', methods=['DELETE'])
def delete_schedule(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM schedule WHERE id = ?', (id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'success': False, 'message': '赛程不存在'})
        
        return jsonify({'success': True, 'message': '删除赛程成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'删除赛程失败: {str(e)}'})
    finally:
        conn.close()

# 比分记录模块

# 获取所有比赛记录
@app.route('/api/match_records', methods=['GET'])
def get_match_records():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM match_record ORDER BY id')
        records = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': records})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取比赛记录失败: {str(e)}'})
    finally:
        conn.close()

# 添加比赛记录
@app.route('/api/match_records', methods=['POST'])
def add_match_record():
    try:
        data = request.get_json()
        schedule_id = data.get('schedule_id')
        game1_team1 = data.get('game1_team1', 0)
        game1_team2 = data.get('game1_team2', 0)
        game2_team1 = data.get('game2_team1', 0)
        game2_team2 = data.get('game2_team2', 0)
        game3_team1 = data.get('game3_team1', 0)
        game3_team2 = data.get('game3_team2', 0)
        winner_id = data.get('winner_id')
        
        if not schedule_id:
            return jsonify({'success': False, 'message': '赛程ID不能为空'})
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 检查赛程是否存在
        cursor.execute('SELECT * FROM schedule WHERE id = ?', (schedule_id,))
        if not cursor.fetchone():
            return jsonify({'success': False, 'message': '赛程不存在'})
        
        # 插入比赛记录
        cursor.execute('''
            INSERT INTO match_record 
            (schedule_id, game1_team1, game1_team2, game2_team1, game2_team2, game3_team1, game3_team2, winner_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (schedule_id, game1_team1, game1_team2, game2_team1, game2_team2, game3_team1, game3_team2, winner_id))
        conn.commit()
        
        # 更新赛程状态为已结束
        cursor.execute('UPDATE schedule SET status = ? WHERE id = ?', ('已结束', schedule_id))
        conn.commit()
        
        # 更新积分
        if winner_id:
            # 获取赛程信息以获取比赛项目
            cursor.execute('SELECT event_id FROM schedule WHERE id = ?', (schedule_id,))
            event_id = cursor.fetchone()['event_id']
            
            # 检查积分记录是否存在
            cursor.execute('SELECT * FROM score WHERE team_id = ? AND event_id = ?', (winner_id, event_id))
            score_record = cursor.fetchone()
            
            if score_record:
                # 更新积分
                new_points = score_record['points'] + 1
                cursor.execute('UPDATE score SET points = ?, update_time = CURRENT_TIMESTAMP WHERE id = ?', 
                              (new_points, score_record['id']))
            else:
                # 创建积分记录
                cursor.execute('INSERT INTO score (team_id, event_id, points) VALUES (?, ?, ?)', (winner_id, event_id, 1))
            conn.commit()
            
            # 更新排名
            update_rankings(cursor, event_id)
        
        # 获取新添加的比赛记录
        cursor.execute('SELECT * FROM match_record WHERE id = ?', (cursor.lastrowid,))
        record = dict(cursor.fetchone())
        return jsonify({'success': True, 'data': record})
    except Exception as e:
        return jsonify({'success': False, 'message': f'添加比赛记录失败: {str(e)}'})
    finally:
        conn.close()

def update_rankings(cursor, event_id):
    # 获取该项目所有队伍的积分
    cursor.execute('SELECT team_id, points FROM score WHERE event_id = ? ORDER BY points DESC', (event_id,))
    teams = cursor.fetchall()
    
    # 更新排名
    for i, team in enumerate(teams):
        cursor.execute('UPDATE score SET ranking = ? WHERE team_id = ? AND event_id = ?', (i + 1, team['team_id'], event_id))

# 成绩统计模块

# 获取积分排名
@app.route('/api/scores', methods=['GET'])
def get_scores():
    try:
        event_id = request.args.get('event_id')
        conn = get_db_connection()
        cursor = conn.cursor()
        
        if event_id:
            cursor.execute('SELECT * FROM score WHERE event_id = ? ORDER BY ranking', (event_id,))
        else:
            cursor.execute('SELECT * FROM score ORDER BY event_id, ranking')
        
        scores = [dict(row) for row in cursor.fetchall()]
        return jsonify({'success': True, 'data': scores})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取积分排名失败: {str(e)}'})
    finally:
        conn.close()

# 数据查询模块

# 按比赛项目查询
@app.route('/api/query/by_event/<int:event_id>', methods=['GET'])
def query_by_event(event_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 查询该项目的所有赛程
        cursor.execute('SELECT * FROM schedule WHERE event_id = ? ORDER BY match_time', (event_id,))
        schedules = [dict(row) for row in cursor.fetchall()]
        
        # 查询该项目的积分排名
        cursor.execute('SELECT * FROM score WHERE event_id = ? ORDER BY ranking', (event_id,))
        scores = [dict(row) for row in cursor.fetchall()]
        
        return jsonify({'success': True, 'data': {'schedules': schedules, 'scores': scores}})
    except Exception as e:
        return jsonify({'success': False, 'message': f'查询失败: {str(e)}'})
    finally:
        conn.close()

# 按队伍查询
@app.route('/api/query/by_team/<int:team_id>', methods=['GET'])
def query_by_team(team_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 查询该队伍的所有赛程
        cursor.execute('SELECT * FROM schedule WHERE team1_id = ? OR team2_id = ? ORDER BY match_time', (team_id, team_id))
        schedules = [dict(row) for row in cursor.fetchall()]
        
        # 查询该队伍的积分
        cursor.execute('SELECT * FROM score WHERE team_id = ? ORDER BY event_id', (team_id,))
        scores = [dict(row) for row in cursor.fetchall()]
        
        return jsonify({'success': True, 'data': {'schedules': schedules, 'scores': scores}})
    except Exception as e:
        return jsonify({'success': False, 'message': f'查询失败: {str(e)}'})
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
