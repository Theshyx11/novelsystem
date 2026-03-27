# 投稿管理系统使用指南

> **首次使用**：先完成「首次配置」三步（配置邮箱 → 获取授权码 → 导入编辑），再开始投稿。

## 这是什么

批量投稿工具。把写好的稿子（docx）通过多个邮箱发给编辑，自动匹配收稿方向，控制发送频率，避免被识别为同一作者。

## 目录结构

```
tools/submission/
├── submit.py              # 主脚本
├── config.json            # 邮箱配置（⚠️ 含密码，不要传到 git）
├── config.example.json    # 邮箱配置模板
├── editors.json           # 编辑库（141个编辑）
├── manuscripts.json       # 稿件注册表（标题+标签）
├── history.json           # 投稿记录（自动生成）
├── templates/
│   └── default.txt        # 邮件正文模板
└── manuscripts/           # 放 docx 稿件
```

## 首次配置

### 1. 配置邮箱

复制模板：
```bash
cp config.example.json config.json
```

编辑 `config.json`，填写你的邮箱信息：

```json
{
  "accounts": [
    {
      "id": "163",
      "email": "你的邮箱@163.com",
      "password": "授权码（不是登录密码）",
      "smtp_host": "smtp.163.com",
      "smtp_port": 465,
      "use_tls": false,
      "sender_name": "你的笔名"
    }
  ],
  "cooldown_days": 3,
  "work_hours": {"start": 9, "end": 18},
  "send_delay_range": [5, 30]
}
```

每个邮箱需要一个不同的笔名，用来伪装不同作者。

### 2. 获取邮箱授权码

**163 邮箱**：
1. 登录 mail.163.com → 设置 → POP3/SMTP/IMAP → 开启 SMTP
2. 按提示发短信验证 → 获得授权码

**QQ 邮箱**：
1. 登录 mail.qq.com → 设置 → 账户 → POP3/SMTP服务 → 开启
2. 按提示发短信验证 → 获得授权码

**Gmail**：
1. 登录 Google 账户 → 安全性 → 先开启两步验证
2. 访问 myaccount.google.com/apppasswords → 生成应用专用密码

### 3. 导入编辑

如果有新的编辑 CSV（列：名字,邮箱,平台,收稿标签）：
```bash
python submit.py import-editors path/to/editors.csv
```

手动添加单个编辑：
```bash
python submit.py add-editor --name "七月" --email "xxx@qq.com" --platform "番茄" --genres "女频,短篇"
```

## 日常使用

### 投稿一篇稿子

**第一步**：把 docx 文件放到 `manuscripts/` 目录

**第二步**：注册稿件（告诉系统这篇稿子的标签）
```bash
python submit.py add-manuscript --file 稿件名.docx --title "书名" --tags "女频,短篇,言情"
```

**第三步**：模拟发送（先看分配结果，不实际发邮件）
```bash
python submit.py dispatch --dry-run --force
```

**第四步**：确认无误后正式发送
```bash
python submit.py dispatch --force
```

`--force` 是忽略工作时间限制。不加的话只能在工作日 9:00-18:00 发送。

### 如果有多篇稿子

把多个 docx 放到 `manuscripts/`，每篇都注册标签，然后 dispatch 会自动：
- 第1篇用第1个邮箱发
- 第2篇用第2个邮箱发
- 第3篇用第3个邮箱发
- 第4篇又回到第1个邮箱

每篇默认发给 3 个匹配的编辑。改数量：
```bash
python submit.py dispatch --dry-run --limit 5
```

## 发送规则

| 规则 | 说明 |
|:---|:---|
| 同一篇稿子 | 只用一个邮箱发，发给 3 个编辑 |
| 不同稿子 | 轮换邮箱（不同"作者"） |
| 同一邮箱→同一编辑 | 3 天冷却期（自动跳过） |
| 标签匹配 | 稿子标签必须出现在编辑收稿标签里才会发 |
| 发送间隔 | 每封之间随机等待 5-30 秒 |

## 其他命令

```bash
# 查看所有编辑
python submit.py list-editors

# 按平台筛选
python submit.py list-editors --platform 番茄

# 查看哪些编辑可用（不在冷却期内）
python submit.py available --account 163

# 查看投稿历史
python submit.py history

# md 转 docx
python submit.py convert path/to/novel.md
```

## 注意事项

1. `config.json` 含邮箱密码，已加入 .gitignore，不会上传到 git
2. 每个邮箱用不同笔名，不要搞混
3. 同一篇稿子不要用不同邮箱发给可能互通的编辑
4. 正式发送前一定先 `--dry-run` 看一遍
5. 编辑的收稿标签要维护准确，标签不对会发错人
