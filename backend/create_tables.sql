-- 创建部门表
CREATE TABLE IF NOT EXISTS department (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建参赛队伍表
CREATE TABLE IF NOT EXISTS team (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    type TEXT NOT NULL, -- 单部门/联合
    departments TEXT, -- JSON格式存储组成部门
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建参赛人员表
CREATE TABLE IF NOT EXISTS player (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER,
    team_id INTEGER,
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (department_id) REFERENCES department(id),
    FOREIGN KEY (team_id) REFERENCES team(id)
);

-- 创建比赛项目表
CREATE TABLE IF NOT EXISTS match_event (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE, -- 男单/女单/男双/女双/混双
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建赛程表
CREATE TABLE IF NOT EXISTS schedule (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER,
    team1_id INTEGER,
    team2_id INTEGER,
    match_time TIMESTAMP,
    status TEXT DEFAULT '未开始', -- 未开始/进行中/已结束
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES match_event(id),
    FOREIGN KEY (team1_id) REFERENCES team(id),
    FOREIGN KEY (team2_id) REFERENCES team(id)
);

-- 创建比赛记录表
CREATE TABLE IF NOT EXISTS match_record (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    schedule_id INTEGER,
    game1_team1 INTEGER DEFAULT 0,
    game1_team2 INTEGER DEFAULT 0,
    game2_team1 INTEGER DEFAULT 0,
    game2_team2 INTEGER DEFAULT 0,
    game3_team1 INTEGER DEFAULT 0,
    game3_team2 INTEGER DEFAULT 0,
    winner_id INTEGER,
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (schedule_id) REFERENCES schedule(id),
    FOREIGN KEY (winner_id) REFERENCES team(id)
);

-- 创建积分表
CREATE TABLE IF NOT EXISTS score (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id INTEGER,
    event_id INTEGER,
    points INTEGER DEFAULT 0,
    ranking INTEGER,
    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (team_id) REFERENCES team(id),
    FOREIGN KEY (event_id) REFERENCES match_event(id),
    UNIQUE(team_id, event_id)
);

-- 插入默认比赛项目
INSERT OR IGNORE INTO match_event (name) VALUES
('男子单打'),
('女子单打'),
('男子双打'),
('女子双打'),
('混合双打');
