#!/usr/bin/env python3
"""投稿管理系统 - 多邮箱批量投稿工具"""

import argparse
import csv
import json
import os
import random
import base64
import smtplib
import ssl
import sys
import time
from datetime import datetime, timedelta
from email import encoders
from email.header import Header
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

BASE_DIR = Path(__file__).parent
CONFIG_PATH = BASE_DIR / "config.json"
EDITORS_PATH = BASE_DIR / "editors.json"
HISTORY_PATH = BASE_DIR / "history.json"
TEMPLATES_DIR = BASE_DIR / "templates"
MANUSCRIPTS_DIR = BASE_DIR / "manuscripts"
MANUSCRIPTS_META_PATH = BASE_DIR / "manuscripts.json"
PROJECT_CONFIG_PATH = Path("E:/novelprintmoney/workspace/project_config.json")


# ── 数据加载 ──

def load_json(path):
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_config():
    if not CONFIG_PATH.exists():
        print(f"错误：找不到配置文件 {CONFIG_PATH}")
        print(f"请复制 config.example.json 为 config.json 并填写邮箱信息")
        sys.exit(1)
    return load_json(CONFIG_PATH)

def load_editors():
    return load_json(EDITORS_PATH)

def load_history():
    return load_json(HISTORY_PATH)

def load_manuscripts_meta():
    if not MANUSCRIPTS_META_PATH.exists():
        return {"manuscripts": []}
    with open(MANUSCRIPTS_META_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_work_genre(work_id):
    """从 project_config.json 获取作品类型"""
    if not PROJECT_CONFIG_PATH.exists():
        return None
    config = load_json(PROJECT_CONFIG_PATH)
    for work in config.get("reference_works", []):
        if work["work_id"] == work_id:
            return work.get("genre", "")
    return None

def match_editor(editor, tags):
    """检查编辑的收稿方向是否匹配稿件标签"""
    editor_genres = " ".join(editor.get("genres", []))
    for tag in tags:
        if tag in editor_genres:
            return True
    return False

# ── 冷却期检查 ──

def check_cooldown(history, account_id, editor_id, cooldown_days):
    """检查同一邮箱→同一编辑是否在冷却期内"""
    now = datetime.now()
    for record in reversed(history):
        if record["account_id"] == account_id and record["editor_id"] == editor_id:
            sent_time = datetime.fromisoformat(record["timestamp"])
            if now - sent_time < timedelta(days=cooldown_days):
                remaining = cooldown_days - (now - sent_time).days
                return False, f"冷却中（还剩{remaining}天）"
    return True, "可发送"

def is_work_hours(config):
    """检查当前是否在工作时间"""
    now = datetime.now()
    if now.weekday() >= 5:  # 周六日
        return False, "非工作日"
    start = config["work_hours"]["start"]
    end = config["work_hours"]["end"]
    if not (start <= now.hour < end):
        return False, f"非工作时间（{start}:00-{end}:00）"
    return True, "工作时间内"


# ── 邮件发送 ──

def send_email(account, editor, manuscript_path, subject, body, dry_run=False):
    """发送带附件的邮件"""
    msg = MIMEMultipart()
    encoded_name = '=?utf-8?b?' + base64.b64encode(account['sender_name'].encode()).decode() + '?='
    msg["From"] = f"{encoded_name} <{account['email']}>"
    msg["To"] = editor["email"]
    msg["Subject"] = Header(subject, "utf-8")
    msg.attach(MIMEText(body, "plain", "utf-8"))

    # 添加 docx 附件
    with open(manuscript_path, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
    encoders.encode_base64(part)
    filename = Path(manuscript_path).name
    part.add_header("Content-Disposition", f"attachment; filename={filename}")
    msg.attach(part)

    if dry_run:
        print(f"  [DRY RUN] {account['email']} → {editor['email']} | {subject}")
        return True

    try:
        if account.get("use_tls", True):
            server = smtplib.SMTP(account["smtp_host"], account["smtp_port"])
            server.starttls()
        else:
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(account["smtp_host"], account["smtp_port"], context=context)

        server.login(account["email"], account["password"])
        server.send_message(msg)
        server.quit()
        print(f"  ✓ {account['sender_name']}({account['email']}) → {editor['name']}({editor['email']})")
        return True
    except Exception as e:
        print(f"  ✗ 发送失败: {e}")
        return False

# ── 模板渲染 ──

def render_template(template_path, **kwargs):
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()
    for key, value in kwargs.items():
        template = template.replace(f"{{{key}}}", str(value))
    return template

def get_word_count(manuscript_path):
    """粗略估算 docx 字数（按文件大小估算）"""
    size = os.path.getsize(manuscript_path)
    return f"{size // 1000}k"  # 粗略估算


# ── 编辑管理命令 ──

def cmd_import_editors(args):
    """从 CSV 导入编辑列表（自动适配列名）"""
    csv_path = args.csv_path
    if not os.path.exists(csv_path):
        print(f"错误：找不到文件 {csv_path}")
        return

    editors = load_editors()
    existing_emails = {e["email"] for e in editors}
    count = 0

    # 列名映射（兼容多种 CSV 格式）
    name_keys = ["name", "名字", "编辑名称", "姓名", "编辑"]
    email_keys = ["email", "邮箱", "邮件"]
    platform_keys = ["platform", "分类", "平台"]
    genres_keys = ["genres", "收稿标签", "收文方向", "类型", "方向", "标签"]
    notes_keys = ["notes", "备注", "稿费/模式", "稿费"]

    def get_field(row, keys, default=""):
        for k in keys:
            if k in row and row[k].strip():
                return row[k].strip()
        return default

    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            email = get_field(row, email_keys)
            if not email or email in existing_emails:
                continue
            name = get_field(row, name_keys)
            genres_raw = get_field(row, genres_keys)
            editor = {
                "id": f"editor_{len(editors) + 1:03d}",
                "name": name,
                "email": email,
                "platform": get_field(row, platform_keys),
                "genres": [g.strip() for g in genres_raw.replace("、", ",").replace("/", ",").split(",") if g.strip()],
                "notes": get_field(row, notes_keys),
            }
            editors.append(editor)
            existing_emails.add(email)
            count += 1

    save_json(EDITORS_PATH, editors)
    print(f"导入完成：新增 {count} 个编辑，总计 {len(editors)} 个")

def cmd_list_editors(args):
    """查看编辑列表"""
    editors = load_editors()
    if not editors:
        print("编辑库为空，请先导入")
        return

    for e in editors:
        if args.platform and e["platform"] != args.platform:
            continue
        if args.genre and args.genre not in e.get("genres", []):
            continue
        genres = ",".join(e.get("genres", []))
        print(f"  {e['id']} | {e['name']} | {e['email']} | {e['platform']} | {genres}")

def cmd_add_editor(args):
    """手动添加编辑"""
    editors = load_editors()
    editor = {
        "id": f"editor_{len(editors) + 1:03d}",
        "name": args.name,
        "email": args.email,
        "platform": args.platform or "",
        "genres": [g.strip() for g in args.genres.split(",")] if args.genres else [],
        "notes": args.notes or "",
    }
    editors.append(editor)
    save_json(EDITORS_PATH, editors)
    print(f"已添加：{editor['id']} | {editor['name']} | {editor['email']}")

# ── 发送命令 ──

def cmd_send(args):
    """单篇投稿"""
    config = load_config()
    editors = load_editors()
    history = load_history()

    account = next((a for a in config["accounts"] if a["id"] == args.account), None)
    if not account:
        print(f"错误：找不到邮箱账户 {args.account}")
        return

    editor = next((e for e in editors if e["id"] == args.editor), None)
    if not editor:
        print(f"错误：找不到编辑 {args.editor}")
        return

    manuscript_path = MANUSCRIPTS_DIR / args.manuscript
    if not manuscript_path.exists():
        print(f"错误：找不到稿件 {manuscript_path}")
        return

    ok, msg = check_cooldown(history, account["id"], editor["id"], config["cooldown_days"])
    if not ok and not args.force:
        print(f"跳过：{account['email']} → {editor['email']} | {msg}")
        print("使用 --force 强制发送")
        return

    title = manuscript_path.stem
    body = render_template(
        TEMPLATES_DIR / "default.txt",
        editor_name=editor["name"],
        sender_name=account["sender_name"],
        manuscript_title=title,
        word_count=get_word_count(manuscript_path),
        genre=",".join(editor.get("genres", ["未分类"])),
    )
    subject = f"投稿：《{title}》"

    success = send_email(account, editor, manuscript_path, subject, body, dry_run=args.dry_run)
    if success and not args.dry_run:
        history.append({
            "timestamp": datetime.now().isoformat(),
            "account_id": account["id"],
            "editor_id": editor["id"],
            "editor_email": editor["email"],
            "manuscript": args.manuscript,
            "subject": subject,
            "status": "sent",
        })
        save_json(HISTORY_PATH, history)

def cmd_batch(args):
    """批量投稿：一篇稿子发给多个编辑"""
    config = load_config()
    editors = load_editors()
    history = load_history()

    account = next((a for a in config["accounts"] if a["id"] == args.account), None)
    if not account:
        print(f"错误：找不到邮箱账户 {args.account}")
        return

    manuscript_path = MANUSCRIPTS_DIR / args.manuscript
    if not manuscript_path.exists():
        print(f"错误：找不到稿件 {manuscript_path}")
        return

    # 筛选编辑
    targets = editors
    if args.genre:
        targets = [e for e in targets if args.genre in e.get("genres", [])]
    if args.platform:
        targets = [e for e in targets if e["platform"] == args.platform]

    # 过滤冷却期
    available = []
    for e in targets:
        ok, msg = check_cooldown(history, account["id"], e["id"], config["cooldown_days"])
        if ok:
            available.append(e)

    if args.limit:
        available = available[:args.limit]

    if not available:
        print("没有可用的编辑（全部在冷却期内或不匹配筛选条件）")
        return

    print(f"准备发送：{args.manuscript} → {len(available)} 个编辑")
    title = manuscript_path.stem
    delay_min, delay_max = config["send_delay_range"]

    for i, editor in enumerate(available):
        body = render_template(
            TEMPLATES_DIR / "default.txt",
            editor_name=editor["name"],
            sender_name=account["sender_name"],
            manuscript_title=title,
            word_count=get_word_count(manuscript_path),
            genre=",".join(editor.get("genres", ["未分类"])),
        )
        subject = f"投稿：《{title}》"

        success = send_email(account, editor, manuscript_path, subject, body, dry_run=args.dry_run)
        if success and not args.dry_run:
            history.append({
                "timestamp": datetime.now().isoformat(),
                "account_id": account["id"],
                "editor_id": editor["id"],
                "editor_email": editor["email"],
                "manuscript": args.manuscript,
                "subject": subject,
                "status": "sent",
            })
            save_json(HISTORY_PATH, history)

        if i < len(available) - 1 and not args.dry_run:
            delay = random.randint(delay_min, delay_max)
            print(f"  等待 {delay} 秒...")
            time.sleep(delay)

    print(f"完成：共发送 {len(available)} 封")

# ── 智能分配命令 ──

def cmd_dispatch(args):
    """多稿多编辑智能分配

    规则：
    1. 每篇稿子通过 work_id 关联 project_config 的 genre，自动匹配编辑收稿方向
    2. 同一篇稿子只用一个邮箱发，发给 3-4 个编辑（--limit 控制，默认3）
    3. 不同稿子用不同邮箱（轮换）
    4. 同一邮箱→同一编辑：冷却期内跳过
    """
    config = load_config()
    editors = load_editors()
    history = load_history()
    accounts = config["accounts"]
    ms_meta = load_manuscripts_meta()

    # 检查工作时间
    if not args.dry_run:
        ok, msg = is_work_hours(config)
        if not ok and not args.force:
            print(f"当前{msg}，使用 --force 强制发送")
            return

    # 扫描稿件
    ms_dir = Path(args.manuscripts_dir) if args.manuscripts_dir else MANUSCRIPTS_DIR
    manuscripts = sorted(ms_dir.glob("*.docx"))
    if not manuscripts:
        print(f"没有找到 docx 稿件：{ms_dir}")
        return

    if not editors:
        print("编辑库为空，请先导入")
        return

    limit = args.limit or 3  # 默认每篇发给3个编辑
    delay_min, delay_max = config["send_delay_range"]
    total_sent = 0

    print(f"找到 {len(manuscripts)} 篇稿件，{len(editors)} 个编辑，{len(accounts)} 个邮箱")
    print(f"每篇稿子最多发给 {limit} 个编辑")
    print()

    for ms_idx, ms_path in enumerate(manuscripts):
        # 每篇稿子用一个邮箱（轮换）
        account = accounts[ms_idx % len(accounts)]
        title = ms_path.stem

        # 从 manuscripts.json 或文件名推断 work_id 和标签
        ms_info = next((m for m in ms_meta.get("manuscripts", []) if m["file"] == ms_path.name), None)

        if ms_info:
            tags = ms_info.get("tags", [])
            work_name = ms_info.get("title", title)
        else:
            # 尝试从文件名推断 work_id（如 siyang_clean_v26.docx → siyang）
            work_id = title.split("_")[0] if "_" in title else ""
            genre = get_work_genre(work_id) if work_id else None
            tags = [genre] if genre else []
            work_name = title

        print(f"[{ms_idx+1}/{len(manuscripts)}] 《{work_name}》 via {account['sender_name']}({account['id']})")
        if tags:
            print(f"  标签：{', '.join(tags)}")
        else:
            print(f"  [!] 无标签，将发给所有编辑")

        # 筛选编辑：标签匹配 + 冷却期检查
        available = []
        for e in editors:
            # 标签匹配（无标签则匹配所有）
            if tags and not match_editor(e, tags):
                continue
            # 冷却期检查
            ok, _ = check_cooldown(history, account["id"], e["id"], config["cooldown_days"])
            if ok:
                available.append(e)

        # 随机打乱，避免每次都发给同一批编辑
        random.shuffle(available)
        available = available[:limit]

        if not available:
            print("  没有匹配的可用编辑，跳过")
            print()
            continue

        print(f"  匹配到 {len(available)} 个编辑")

        for i, editor in enumerate(available):
            body = render_template(
                TEMPLATES_DIR / "default.txt",
                editor_name=editor["name"].split("·")[-1].split("（")[0] if "·" in editor["name"] else editor["name"],
                sender_name=account["sender_name"],
                manuscript_title=work_name,
                word_count=get_word_count(ms_path),
                genre=",".join(editor.get("genres", ["未分类"])),
            )
            subject = f"投稿：《{work_name}》"

            success = send_email(account, editor, ms_path, subject, body, dry_run=args.dry_run)
            if success and not args.dry_run:
                history.append({
                    "timestamp": datetime.now().isoformat(),
                    "account_id": account["id"],
                    "editor_id": editor["id"],
                    "editor_email": editor["email"],
                    "manuscript": ms_path.name,
                    "subject": subject,
                    "status": "sent",
                })
                save_json(HISTORY_PATH, history)
                total_sent += 1

            if not args.dry_run and (i < len(available) - 1 or ms_idx < len(manuscripts) - 1):
                delay = random.randint(delay_min, delay_max)
                print(f"  等待 {delay} 秒...")
                time.sleep(delay)

        print()

    print(f"分配完成：共发送 {total_sent} 封")


# ── 历史查询 ──

def cmd_history(args):
    """查看投稿历史"""
    history = load_history()
    if not history:
        print("暂无投稿记录")
        return

    for r in reversed(history[-20:]):
        ts = r["timestamp"][:16].replace("T", " ")
        print(f"  {ts} | {r['account_id']} → {r.get('editor_email', r['editor_id'])} | {r['manuscript']}")

def cmd_available(args):
    """查看可用编辑（排除冷却期内的）"""
    config = load_config()
    editors = load_editors()
    history = load_history()

    account_id = args.account
    if account_id:
        account = next((a for a in config["accounts"] if a["id"] == account_id), None)
        if not account:
            print(f"错误：找不到邮箱账户 {account_id}")
            return

    count = 0
    for e in editors:
        if account_id:
            ok, msg = check_cooldown(history, account_id, e["id"], config["cooldown_days"])
            status = "✓" if ok else f"✗ {msg}"
        else:
            status = "✓"
        if not account_id or ok:
            genres = ",".join(e.get("genres", []))
            print(f"  {status} {e['id']} | {e['name']} | {e['platform']} | {genres}")
            count += 1

    print(f"\n可用编辑：{count}/{len(editors)}")

# ── MD 转 DOCX ──

def md_to_docx(md_path, docx_path):
    """将 markdown 文件转为 docx"""
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    doc = Document()

    # 页面设置
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)

    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        line = line.rstrip("\n")

        # 跳过元数据块
        if line.startswith("**work_id**") or line.startswith("**版本**") or line.startswith("**生成"):
            continue
        if line == "---":
            continue

        # 标题
        if line.startswith("# "):
            p = doc.add_heading(line[2:].strip(), level=1)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("**") and line.endswith("**"):
            # 章节标题如 **01**
            title = line.strip("*").strip()
            p = doc.add_heading(title, level=2)
        elif line.strip() == "":
            continue
        else:
            p = doc.add_paragraph(line)
            p.style.font.size = Pt(12)
            p.style.font.name = "宋体"
            p.paragraph_format.first_line_indent = Pt(24)
            p.paragraph_format.line_spacing = 1.5

    doc.save(docx_path)
    return docx_path

def cmd_add_manuscript(args):
    """注册稿件到 manuscripts.json"""
    meta = load_manuscripts_meta()
    manuscripts = meta.get("manuscripts", [])

    # 检查文件是否存在
    file_path = MANUSCRIPTS_DIR / args.file
    if not file_path.exists():
        print(f"错误：找不到文件 {file_path}")
        return

    # 检查是否已注册
    existing = next((m for m in manuscripts if m["file"] == args.file), None)
    if existing:
        # 更新
        existing["title"] = args.title or existing["title"]
        existing["tags"] = [t.strip() for t in args.tags.split(",")] if args.tags else existing["tags"]
        existing["work_id"] = args.work_id or existing.get("work_id", "")
        print(f"已更新：{args.file}")
    else:
        # 新增
        entry = {
            "file": args.file,
            "title": args.title or file_path.stem,
            "work_id": args.work_id or "",
            "tags": [t.strip() for t in args.tags.split(",")] if args.tags else [],
        }
        manuscripts.append(entry)
        print(f"已注册：{args.file} | 标签：{entry['tags']}")

    meta["manuscripts"] = manuscripts
    save_json(MANUSCRIPTS_META_PATH, meta)

def cmd_convert(args):
    """将 md 文件转为 docx"""
    md_path = Path(args.md_path)
    if not md_path.exists():
        print(f"错误：找不到文件 {md_path}")
        return

    if args.output:
        docx_path = Path(args.output)
    else:
        docx_path = MANUSCRIPTS_DIR / (md_path.stem + ".docx")

    md_to_docx(md_path, docx_path)
    print(f"转换完成：{docx_path}")


# ── CLI 入口 ──

def main():
    parser = argparse.ArgumentParser(description="投稿管理系统")
    sub = parser.add_subparsers(dest="command")

    # import-editors
    p = sub.add_parser("import-editors", help="从 CSV 导入编辑列表")
    p.add_argument("csv_path", help="CSV 文件路径")

    # list-editors
    p = sub.add_parser("list-editors", help="查看编辑列表")
    p.add_argument("--platform", help="按平台筛选")
    p.add_argument("--genre", help="按类型筛选")

    # add-editor
    p = sub.add_parser("add-editor", help="手动添加编辑")
    p.add_argument("--name", required=True, help="编辑名字")
    p.add_argument("--email", required=True, help="编辑邮箱")
    p.add_argument("--platform", help="平台")
    p.add_argument("--genres", help="收稿类型（逗号分隔）")
    p.add_argument("--notes", help="备注")

    # send
    p = sub.add_parser("send", help="单篇投稿")
    p.add_argument("--manuscript", required=True, help="稿件文件名")
    p.add_argument("--editor", required=True, help="编辑 ID")
    p.add_argument("--account", required=True, help="邮箱账户 ID")
    p.add_argument("--dry-run", action="store_true", help="模拟发送")
    p.add_argument("--force", action="store_true", help="忽略冷却期")

    # batch
    p = sub.add_parser("batch", help="批量投稿（一篇稿子发给多个编辑）")
    p.add_argument("--manuscript", required=True, help="稿件文件名")
    p.add_argument("--account", required=True, help="邮箱账户 ID")
    p.add_argument("--genre", help="按类型筛选编辑")
    p.add_argument("--platform", help="按平台筛选编辑")
    p.add_argument("--limit", type=int, help="最多发送数量")
    p.add_argument("--dry-run", action="store_true", help="模拟发送")

    # dispatch
    p = sub.add_parser("dispatch", help="多稿多编辑智能分配")
    p.add_argument("--manuscripts-dir", help="稿件目录（默认 manuscripts/）")
    p.add_argument("--limit", type=int, help="每篇稿子最多发给几个编辑")
    p.add_argument("--dry-run", action="store_true", help="模拟发送")
    p.add_argument("--force", action="store_true", help="忽略工作时间限制")

    # history
    p = sub.add_parser("history", help="查看投稿历史")

    # available
    p = sub.add_parser("available", help="查看可用编辑")
    p.add_argument("--account", help="指定邮箱账户查看冷却状态")

    # convert
    p = sub.add_parser("convert", help="将 md 文件转为 docx")
    p.add_argument("md_path", help="md 文件路径")
    p.add_argument("--output", help="输出路径（默认存到 manuscripts/）")

    # add-manuscript
    p = sub.add_parser("add-manuscript", help="注册稿件（标题+标签）")
    p.add_argument("--file", required=True, help="docx 文件名（在 manuscripts/ 下）")
    p.add_argument("--title", help="稿件标题（显示名）")
    p.add_argument("--tags", help="标签（逗号分隔，如：女频言情,短篇）")
    p.add_argument("--work-id", help="关联的 work_id")

    args = parser.parse_args()

    commands = {
        "import-editors": cmd_import_editors,
        "list-editors": cmd_list_editors,
        "add-editor": cmd_add_editor,
        "send": cmd_send,
        "batch": cmd_batch,
        "dispatch": cmd_dispatch,
        "history": cmd_history,
        "available": cmd_available,
        "convert": cmd_convert,
        "add-manuscript": cmd_add_manuscript,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
