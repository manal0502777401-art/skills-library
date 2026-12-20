#!/usr/bin/env python3
"""
Weekly Skills Library Sync & Rebuild Script.
- Loads existing data/skills_catalog.json
- Scans custom-skills/*/SKILL.md for any newly added user skills
- Fetches latest updates from configured public sources in data/sources.json (best-effort, non-blocking)
- Enriches all skills with accurate Arabic concise explanations using word-boundary matching
- Rebuilds README.md, 00-active-skills/, categories/, plugins/, data/, and updates embedded data in index.html & dashboard/index.html
- Logs run details to data/update_log.json
"""
import os, re, glob, json, datetime, urllib.request
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/manal0502777401-art/skills-library"
PAGES_URL = "https://manal0502777401-art.github.io/skills-library/"

EXACT_SKILL_AR = {
    ("builtin", "agy-customizations"): ("دليل تخصيص Antigravity وبناء المهارات والقواعد والـ Hooks والـ MCP.", "عند رغبتك في إنشاء مهارة جديدة أو تخصيص سلوك الوكيل"),
    ("builtin", "antigravity-guide"): ("مرجع رسمي لميزات Antigravity والنماذج والخطط والأسعار وواجهة CLI.", "عند الاستفسار عن ميزات أو إعدادات أو خطط Antigravity"),
    ("builtin", "env-setup"): ("فحص المشروع وتثبيت المتطلبات والحزم والتحقق من البناء والاختبارات.", "عند بدء العمل على مستودع جديد أو تهيئة بيئة التشغيل"),
    ("builtin", "generative_ui"): ("إنشاء واجهات ورسوم بيانية ولوحات تحكم HTML تفاعلية غنية.", "عند طلب لوحة تحكم أو رسم توضيحي أو أداة تفاعلية"),
    ("builtin", "migrate-workflows"): ("تحويل تدفقات العمل القديمة (Workflows) تلقائياً إلى مهارات SKILL.md حديثة.", "عند ترقية ملفات workflows قديمة إلى نظام المهارات الجديد"),
    ("builtin", "run-workflow"): ("تشغيل وتنفيذ تدفقات العمل المعرّفة خطوة بخطوة داخل مساحة العمل.", "عند تشغيل workflow محفوظ مسبقاً في المشروع"),
    ("builtin", "web-app-development"): ("تصميم وبناء وتطوير تطبيقات وصفحات الويب الحديثة بـ HTML/React/Next.js.", "عند بناء موقع أو تطبيق ويب أو تحسين تصميم واجهة"),
    ("github", "github"): ("إدارة مستودعات GitHub وطلبات الدمج والمشاكل وGitHub Actions عبر gh CLI.", "عند مراجعة PR أو فحص CI أو البحث والعمل على مستودعات GitHub"),
}

# Strict word-boundary action verbs (ordered by specificity)
ACTION_PATTERNS = [
    (r"\b(audit|scan|inspect|verify|validate|lint|check)\b", "فحص وتدقيق"),
    (r"\b(debug|troubleshoot|diagnose|fix|investigate|triage|resolve)\b", "تشخيص وحل مشكلات"),
    (r"\b(deploy|publish|host|ship|release|provision|launch)\b", "نشر وإطلاق"),
    (r"\b(create|build|generate|scaffold|draft|author|bootstrap|compose|design)\b", "إنشاء وبناء"),
    (r"\b(configure|setup|set up|install|customize|tune|migrate|upgrade|update|edit)\b", "إعداد وتخصيص"),
    (r"\b(search|find|lookup|discover|research|retrieve|query|fetch|extract|scrape|crawl)\b", "بحث واستخراج"),
    (r"\b(analyze|analyse|report|summarize|monitor|track|trace|observe|measure|profile)\b", "تحليل ومراقبة"),
    (r"\b(test|qa|e2e|benchmark|simulate)\b", "اختبار ومحاكاة"),
    (r"\b(automate|workflow|pipeline|sync|connect|integrate|trigger)\b", "أتمتة وربط"),
    (r"\b(review|plan|brainstorm|guide|architect)\b", "إرشاد ومراجعة"),
    (r"\b(secure|authenticate|protect|firewall|encrypt|authorize)\b", "تأمين وإدارة صلاحيات"),
    (r"\b(transcribe|translate|convert|export|import|parse|transform)\b", "تحويل ومعالجة"),
    (r"\b(manage|administer|operate|organize|schedule|assign|prioritize)\b", "إدارة وتنظيم"),
]

# Strict regex word-boundary topic patterns (ZERO accidental substring hits!)
TOPIC_PATTERNS = [
    (r"\b(invoic\w*)\b", "الفواتير"),
    (r"\b(expense\w*)\b", "المصروفات"),
    (r"\b(banking|bank\w*)\b", "الحسابات البنكية"),
    (r"\b(bills?|billing)\b", "فواتير الموردين"),
    (r"\b(purchase\w*)\b", "المشتريات"),
    (r"\b(sales?)\b", "المبيعات وأوامر البيع"),
    (r"\b(journal\w*)\b", "القيود المحاسبية"),
    (r"\b(tax|taxes|taxation)\b", "الضرائب والأصناف"),
    (r"\b(currenc\w*)\b", "العملات وأسعار الصرف"),
    (r"\b(credit[- ]?notes?)\b", "الإشعارات الدائنة"),
    (r"\b(fixed[- ]?assets?)\b", "الأصول الثابتة"),
    (r"\b(vendor\w*)\b", "الموردين والتسويات"),
    (r"\b(contacts?|customers?|leads?)\b", "العملاء وجهات الاتصال"),
    (r"\b(tickets?|support)\b", "تذاكر الدعم الفني"),
    (r"\b(sla|slas)\b", "اتفاقيات مستوى الخدمة SLA"),
    (r"\b(tasks?|tasklists?)\b", "المهام وقوائم العمل"),
    (r"\b(timelogs?|timesheet\w*)\b", "سجلات الوقت"),
    (r"\b(phases?|milestones?)\b", "مراحل المشروع"),
    (r"\b(blueprints?)\b", "مخططات سير العمل"),
    (r"\b(jira|github[- ]?issues?|bug[- ]?report)\b", "المشكلات والتذاكر"),
    (r"\b(emails?|mail|dmarc|spf|dkim)\b", "البريد الإلكتروني"),
    (r"\b(sms|messaging|messages?)\b", "الرسائل والاتصالات"),
    (r"\b(whatsapp)\b", "رسائل واتساب"),
    (r"\b(voice|audio|speech|calls?)\b", "الصوتيات والمكالمات"),
    (r"\b(videos?)\b", "الفيديو"),
    (r"\b(images?|photos?|graphics?)\b", "الصور والرسوميات"),
    (r"\b(3d|mesh|meshes|glb|obj|blender)\b", "النماذج ثلاثية الأبعاد"),
    (r"\b(cad|geometry|parametric)\b", "التصميم الهندسي CAD"),
    (r"\b(domains?|dns)\b", "النطاقات وإعدادات DNS"),
    (r"\b(firewall|waf|ddos)\b", "جدار الحماية والأمان"),
    (r"\b(cache|caching|cdn)\b", "التخزين المؤقت Cache وCDN"),
    (r"\b(queues?|messaging-queue)\b", "قوائم الانتظار Queues"),
    (r"\b(schedules?|cron)\b", "المهام المجدولة Cron"),
    (r"\b(sandbox\w*)\b", "بيئات التشغيل المعزولة Sandbox"),
    (r"\b(storage|blob|bucket\w*)\b", "التخزين السحابي والملفات"),
    (r"\b(variables?|env|environment|secrets?)\b", "المتغيرات وإعدادات البيئة"),
    (r"\b(collections?|requests?|endpoints?)\b", "مجموعات وطلبات الـ API"),
    (r"\b(databases?|postgres|mongodb|neo4j|firestore|tables?)\b", "قواعد البيانات"),
    (r"\b(sql|queries|query)\b", "الاستعلامات وSQL"),
    (r"\b(bigquery|bigframes)\b", "تحليلات BigQuery"),
    (r"\b(pyspark|dataproc|apache[- ]?spark)\b", "معالجة البيانات بـ Spark"),
    (r"\b(machine learning|ml|supervised|inference|training)\b", "تعلّم الآلة والنماذج"),
    (r"\b(ai|llm|llms|genai)\b", "الذكاء الاصطناعي والنماذج اللغوية"),
    (r"\b(agents?|agentic|mcp)\b", "وكلاء الذكاء الاصطناعي"),
    (r"\b(auth|authentication|oauth|sso|jwt|login|rbac|mfa|passkey)\b", "المصادقة والهوية والصلاحيات"),
    (r"\b(flags?|feature[- ]?flags?)\b", "مفاتيح الميزات Feature Flags"),
    (r"\b(deploy\w*|cicd|ci/cd|releases?)\b", "النشر والـ CI/CD"),
    (r"\b(pipelines?|workflows?)\b", "خطوط المعالجة وسير العمل"),
    (r"\b(logs?|logging)\b", "السجلات Logs"),
    (r"\b(tracing|traces?|opentelemetry|spans?)\b", "التتبع والأداء Tracing"),
    (r"\b(metrics?|dashboards?|charts?|analytics?)\b", "المقاييس واللوحات والتحليلات"),
    (r"\b(alerts?|alarms?|monitors?|monitoring)\b", "التنبيهات والمراقبة"),
    (r"\b(incidents?|on[- ]?call|outages?)\b", "الحوادث والاستجابة للأعطال"),
    (r"\b(security|vulnerabilit\w*|threats?|malware|soc)\b", "الأمن السيبراني والثغرات"),
    (r"\b(seo|aeo|geo|crawlers?|keywords?|backlinks?)\b", "تحسين محركات البحث SEO/GEO"),
    (r"\b(design[- ]?system|ui|ux|figma|styles?|themes?)\b", "التصميم وأنظمة الواجهات"),
    (r"\b(components?|widgets?|blocks?)\b", "مكونات الواجهة"),
    (r"\b(layouts?|responsive|css)\b", "تخطيط الصفحات والتنسيق"),
    (r"\b(animations?|transitions?)\b", "الحركات والتأثيرات البصرية"),
    (r"\b(barcode\w*|sparkscan|qr|id[- ]?capture|scanner|scanning)\b", "مسح الباركود والهويات"),
    (r"\b(navigation|routing|routes?|middleware)\b", "التنقل وتوجيه المسارات"),
    (r"\b(state[- ]?management|redux|riverpod|bloc)\b", "إدارة الحالة State"),
    (r"\b(tests?|testing|tdd|unit[- ]?tests?|e2e)\b", "الاختبارات البرمجية"),
    (r"\b(performance|optimi[sz]\w*|latency|profiling)\b", "تحسين الأداء والسرعة"),
    (r"\b(meetings?|minutes)\b", "محاضر الاجتماعات"),
    (r"\b(lectures?|study[- ]?notes)\b", "ملخصات المحاضرات"),
    (r"\b(interviews?)\b", "تحليل المقابلات"),
    (r"\b(contracts?|agreements?|signatures?|signing)\b", "العقود والتوقيع الإلكتروني"),
    (r"\b(case[- ]?law|cases?|court\w*|litigation|legislation|legal)\b", "القضايا والتشريعات القانونية"),
    (r"\b(proteins?|molecules?|molecular|structural)\b", "البنية الجزيئية والبروتينات"),
    (r"\b(genom\w*|dna|rna|sequenc\w*)\b", "الجينوم والتسلسل الحيوي"),
    (r"\b(chemistry|chemical|compounds?|reactions?)\b", "الكيمياء والمركبات"),
    (r"\b(mass[- ]?spec\w*|spectra|proteomics)\b", "مطيافية الكتلة"),
    (r"\b(earth|climate|geolog\w*|geospatial|satellite)\b", "علوم الأرض والمناخ"),
    (r"\b(robot\w*|kinematics|actuators?|ros|control)\b", "الروبوتات والتحكم"),
    (r"\b(simulation|simulat\w*|physics)\b", "المحاكاة والنمذجة"),
    (r"\b(maps?|places|geocod\w*|directions)\b", "الخرائط والمواقع"),
    (r"\b(docs?|documents?|documentation|readme)\b", "المستندات والتوثيق"),
    (r"\b(slides?|presentations?)\b", "العروض التقديمية"),
    (r"\b(sheets?|spreadsheets?)\b", "جداول البيانات"),
    (r"\b(calendar|events?|registrations?)\b", "التقويم والفعاليات"),
    (r"\b(wordpress)\b", "مواقع ومحتوى WordPress"),
    (r"\b(wix)\b", "مواقع وتطبيقات Wix"),
    (r"\b(flutter|dart)\b", "تطبيقات Flutter"),
    (r"\b(expo|react[- ]?native)\b", "تطبيقات Expo / React Native"),
    (r"\b(android|kotlin|gradle)\b", "تطبيقات Android"),
    (r"\b(react|next\.?js|frontend)\b", "تطبيقات React و Next.js"),
    (r"\b(webhooks?)\b", "الويب هوك والربط البرمجي"),
    (r"\b(api|apis|rest|graphql)\b", "واجهات البرمجة API"),
    (r"\b(cli)\b", "أوامر سطر الأوامر CLI"),
    (r"\b(sdk)\b", "حزمة التطوير SDK"),
]

ICONS = {
    "sparkles": "✨", "code": "💻", "globe": "🌐", "cloud": "☁️", "database": "🗄️",
    "activity": "📈", "shield": "🛡️", "cpu": "🤖", "palette": "🎨", "file-text": "📄",
    "kanban": "📋", "zap": "⚡", "briefcase": "💼", "scale": "⚖️", "flask": "🔬",
}

def clean_name_phrase(name, plugin):
    n = name
    for pref in [plugin + "-", plugin.replace("-plugin", "") + "-", plugin.split("-")[0] + "-"]:
        if n.lower().startswith(pref.lower()) and len(n) > len(pref) + 2:
            n = n[len(pref):]
            break
    return n.replace("-", " ").replace("_", " ").strip()

def build_arabic_skill_summary(skill):
    key = (skill["plugin"], skill["name"])
    if key in EXACT_SKILL_AR:
        return EXACT_SKILL_AR[key]

    name = skill["name"]
    plugin = skill["plugin"]
    desc = skill.get("description", "") or ""
    name_spaced = name.replace("-", " ").replace("_", " ")
    low_name = name_spaced.lower()
    low_desc = desc.lower()

    # Action verb: check name first, then description
    action_ar = "تشغيل وإدارة"
    for pat, verb in ACTION_PATTERNS:
        if re.search(pat, low_name):
            action_ar = verb
            break
    else:
        for pat, verb in ACTION_PATTERNS:
            if re.search(pat, low_desc):
                action_ar = verb
                break

    # Topic: prioritize skill name matches, then description (strict word boundaries!)
    topics = []
    for pat, ar_label in TOPIC_PATTERNS:
        if re.search(pat, low_name) and ar_label not in topics:
            topics.append(ar_label)
        if len(topics) >= 2:
            break
    if not topics:
        # Check only first sentence of description for primary subject
        first_sent = low_desc.split(".")[0][:140]
        for pat, ar_label in TOPIC_PATTERNS:
            if re.search(pat, first_sent) and ar_label not in topics:
                topics.append(ar_label)
            if len(topics) >= 1:
                break

    plug_short = plugin.replace("-plugin", "").replace("-antigravity", "").replace("-skills", "")
    clean_part = clean_name_phrase(name, plugin)

    if topics:
        topic_str = " و".join(topics)
        summary_ar = f"{action_ar} {topic_str} عبر {plug_short} ({clean_part})."
        use_case_ar = f"عند الحاجة إلى {action_ar} {topic_str}"
    else:
        plug_ar = skill.get("plugin_ar", plug_short)
        summary_ar = f"{action_ar} «{clean_part}» ضمن {plug_ar}."
        use_case_ar = f"عند العمل على {clean_part} في {plug_short}"

    return summary_ar, use_case_ar

def parse_custom_skills(existing_ids):
    """Discover user-added custom skills placed in custom-skills/<name>/SKILL.md."""
    added = []
    for path in sorted(glob.glob(os.path.join(ROOT, "custom-skills", "*", "SKILL.md"))):
        try:
            text = open(path, encoding="utf-8", errors="ignore").read(6000)
            m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
            name, desc, cat = "", "", "core-agy"
            if m:
                fm = m.group(1)
                nm = re.search(r"^name:\s*(.+)$", fm, re.M)
                if nm: name = nm.group(1).strip().strip("\"'")
                dm = re.search(r"^description:\s*(.+?)(?=\n[a-zA-Z0-9_-]+:|\Z)", fm, re.S | re.M)
                if dm: desc = " ".join(l.strip().lstrip(">-|").strip() for l in dm.group(1).splitlines()).strip().strip("\"'")
                cm = re.search(r"^category:\s*(.+)$", fm, re.M)
                if cm: cat = cm.group(1).strip().strip("\"'")
            if not name:
                name = os.path.basename(os.path.dirname(path))
            sid = f"custom/{name}"
            if sid not in existing_ids:
                added.append({
                    "id": sid,
                    "plugin": "custom",
                    "plugin_ar": "مهارات مخصصة مضافة من المستخدم",
                    "name": name,
                    "description": desc or f"Custom user skill: {name}",
                    "source": "custom",
                    "status": "active",
                    "category": cat,
                    "added_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
                })
        except Exception:
            pass
    return added

def fetch_public_registry_updates(existing_ids):
    """Best-effort weekly discovery of new public skills from data/sources.json."""
    sources_path = os.path.join(ROOT, "data", "sources.json")
    if not os.path.exists(sources_path):
        return [], []
    cfg = json.load(open(sources_path, encoding="utf-8"))
    new_skills = []
    checked_sources = []
    for src in cfg.get("sources", []):
        if not src.get("enabled", True):
            continue
        url = src.get("url", "")
        src_name = src.get("name", url)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "skills-library-weekly-sync/1.0"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            items = data if isinstance(data, list) else data.get("skills", data.get("items", []))
            count_new = 0
            for it in items:
                if not isinstance(it, dict):
                    continue
                nm = str(it.get("name", "")).strip()
                pl = str(it.get("plugin", src.get("default_plugin", "community"))).strip()
                if not nm:
                    continue
                sid = f"{pl}/{nm}"
                if sid not in existing_ids:
                    existing_ids.add(sid)
                    new_skills.append({
                        "id": sid,
                        "plugin": pl,
                        "plugin_ar": it.get("plugin_ar", f"إضافة مجتمعية: {pl}"),
                        "name": nm,
                        "description": str(it.get("description", "")).strip(),
                        "source": "weekly_sync",
                        "status": "catalog",
                        "category": it.get("category", src.get("default_category", "ai-research")),
                        "added_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
                    })
                    count_new += 1
            checked_sources.append({"name": src_name, "status": "ok", "new_count": count_new})
        except Exception as e:
            checked_sources.append({"name": src_name, "status": "skipped", "reason": str(e)[:120]})
    return new_skills, checked_sources

def rebuild_all():
    cat_path = os.path.join(ROOT, "data", "skills_catalog.json")
    catalog = json.load(open(cat_path, encoding="utf-8"))
    categories = catalog["categories"]
    skills = catalog["skills"]
    cat_lookup = {c["id"]: c for c in categories}
    valid_cats = set(cat_lookup.keys())

    existing_ids = {s["id"] for s in skills}
    custom_added = parse_custom_skills(existing_ids)
    for s in custom_added:
        if s["category"] not in valid_cats:
            s["category"] = "core-agy"
        existing_ids.add(s["id"])
        skills.append(s)

    remote_added, checked_sources = fetch_public_registry_updates(existing_ids)
    for s in remote_added:
        if s["category"] not in valid_cats:
            s["category"] = "ai-research"
        skills.append(s)

    # Re-enrich every skill cleanly with strict word-boundary Arabic summaries
    for s in skills:
        summary_ar, use_case_ar = build_arabic_skill_summary(s)
        s["summary_ar"] = summary_ar
        s["use_case_ar"] = use_case_ar
        c = cat_lookup[s["category"]]
        s["github_file"] = f"{c['folder']}/plugins/{s['plugin']}.md"

    # Recalculate category counts
    by_cat = defaultdict(list)
    by_plugin = defaultdict(list)
    active_skills = []
    for s in skills:
        by_cat[s["category"]].append(s)
        by_plugin[s["plugin"]].append(s)
        if s["status"] == "active":
            active_skills.append(s)

    for c in categories:
        cs = by_cat[c["id"]]
        c["skill_count"] = len(cs)
        c["plugins"] = sorted(set(x["plugin"] for x in cs))
        c["plugin_count"] = len(c["plugins"])
        c["active_count"] = sum(1 for x in cs if x["status"] == "active")

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    # Next Sunday 06:00 UTC
    days_ahead = (6 - now_utc.weekday()) % 7
    if days_ahead == 0 and now_utc.hour >= 6:
        days_ahead = 7
    next_sun = (now_utc + datetime.timedelta(days=days_ahead)).replace(hour=6, minute=0, second=0, microsecond=0)

    catalog["meta"]["total_skills"] = len(skills)
    catalog["meta"]["total_categories"] = len(categories)
    catalog["meta"]["total_plugins"] = len(set(s["plugin"] for s in skills if s["plugin"] != "builtin"))
    catalog["meta"]["active_skills_count"] = len(active_skills)
    catalog["meta"]["last_updated_utc"] = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    catalog["meta"]["next_scheduled_utc"] = next_sun.strftime("%Y-%m-%dT%H:%M:%SZ")
    catalog["meta"]["repo_url"] = REPO_URL
    catalog["meta"]["pages_url"] = PAGES_URL

    # Update log
    log_path = os.path.join(ROOT, "data", "update_log.json")
    log_data = {"schedule": "كل يوم أحد الساعة 09:00 صباحاً بتوقيت السعودية (06:00 UTC)", "cron": "0 6 * * 0", "runs": []}
    if os.path.exists(log_path):
        try:
            old = json.load(open(log_path, encoding="utf-8"))
            if isinstance(old.get("runs"), list):
                log_data["runs"] = old["runs"][:25]
        except Exception:
            pass
    new_total_added = len(custom_added) + len(remote_added)
    log_data["last_updated_utc"] = catalog["meta"]["last_updated_utc"]
    log_data["next_scheduled_utc"] = catalog["meta"]["next_scheduled_utc"]
    log_data["total_skills"] = len(skills)
    log_data["total_plugins"] = catalog["meta"]["total_plugins"]
    log_data["runs"].insert(0, {
        "timestamp_utc": catalog["meta"]["last_updated_utc"],
        "total_skills": len(skills),
        "new_skills_added": new_total_added,
        "custom_added": len(custom_added),
        "remote_added": len(remote_added),
        "sources_checked": checked_sources,
    })
    log_data["runs"] = log_data["runs"][:30]

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log_data, f, ensure_ascii=False, indent=2)

    # Save JSON data files
    with open(cat_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ROOT, "data", "categories_summary.json"), "w", encoding="utf-8") as f:
        json.dump(categories, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ROOT, "data", "active_skills.json"), "w", encoding="utf-8") as f:
        json.dump(active_skills, f, ensure_ascii=False, indent=2)

    plugins_summary = []
    for pl, items in sorted(by_plugin.items()):
        cid = items[0]["category"]
        plugins_summary.append({
            "plugin": pl,
            "plugin_ar": items[0].get("plugin_ar", pl),
            "category_id": cid,
            "category_ar": cat_lookup[cid]["name_ar"],
            "category_folder": cat_lookup[cid]["folder"],
            "github_file": f"{cat_lookup[cid]['folder']}/plugins/{pl}.md",
            "skill_count": len(items),
            "active_count": sum(1 for x in items if x["status"] == "active"),
            "skills": [x["name"] for x in items],
        })
    with open(os.path.join(ROOT, "data", "plugins_summary.json"), "w", encoding="utf-8") as f:
        json.dump(plugins_summary, f, ensure_ascii=False, indent=2)

    # Rebuild Markdown files
    act_md = [
        "# ✅ المهارات المفعّلة وجاهزة للاستخدام الفوري (Active Skills)",
        "",
        "> **ما هذا القسم؟** يعرض المهارات المفعّلة حالياً داخل بيئة العمل مع شرح مختصر لوظيفة كل مهارة قبل الاستعمال.",
        "",
        f"[🖥️ فتح لوحة التحكم المباشرة]({PAGES_URL}) | [← الصفحة الرئيسية](../README.md) | [🧩 دليل الإضافات](../plugins/README.md)",
        "",
        "| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | القسم |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for s in active_skills:
        c = cat_lookup[s["category"]]
        act_md.append(f"| **`{s['name']}`** | {s['summary_ar']} | {s['use_case_ar']} | [{c['name_ar']}](../{c['folder']}/README.md) |")
    act_md.extend(["", "## أوامر تشغيل سريعة", ""])
    for s in active_skills:
        act_md.append(f"### `{s['name']}` — {s['summary_ar']}")
        act_md.append("```text")
        act_md.append(f"استخدم مهارة {s['name']} لمساعدتي في: [اكتب تفاصيل طلبك هنا]")
        act_md.append("```")
        act_md.append("")
    with open(os.path.join(ROOT, "00-active-skills", "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(act_md))

    for c in categories:
        c_dir = os.path.join(ROOT, c["folder"])
        p_dir = os.path.join(c_dir, "plugins")
        os.makedirs(p_dir, exist_ok=True)
        c_skills = by_cat[c["id"]]
        c_by_plug = defaultdict(list)
        for s in c_skills:
            c_by_plug[s["plugin"]].append(s)

        with open(os.path.join(c_dir, "skills.json"), "w", encoding="utf-8") as f:
            json.dump({"category": c, "skills": c_skills}, f, ensure_ascii=False, indent=2)

        icon = ICONS.get(c["icon"], "📦")
        cat_md = [
            f"# {icon} {c['name_ar']} ({c['name_en']})",
            "",
            f"[🖥️ فتح هذا القسم في لوحة التحكم]({PAGES_URL}#cat={c['id']}) | [← الصفحة الرئيسية](../../README.md) | [🧩 دليل الإضافات](../../plugins/README.md)",
            "",
            "## 💡 شرح القسم قبل الاستعمال",
            "",
            c["guide_ar"],
            "",
            "**متى تستعين بهذا القسم؟**",
        ]
        for tip in c["when_to_use_ar"]:
            cat_md.append(f"- {tip}")
        cat_md.extend([
            "",
            "## 📊 ملخص القسم",
            "",
            "| إجمالي المهارات | عدد الإضافات | المهارات المفعّلة | ملف البيانات |",
            "| :---: | :---: | :---: | :---: |",
            f"| **{c['skill_count']}** | **{c['plugin_count']}** | **{c['active_count']}** | [`skills.json`](./skills.json) |",
            "",
            "## 🧩 الإضافات داخل هذا القسم",
            "",
            "| الإضافة | شرح الإضافة بالعربية | عدد المهارات | الحالة | ملف المهارات |",
            "| :--- | :--- | :---: | :---: | :--- |",
        ])
        for pl in sorted(c_by_plug.keys()):
            p_skills = sorted(c_by_plug[pl], key=lambda x: x["name"])
            p_active = sum(1 for x in p_skills if x["status"] == "active")
            st_txt = f"✅ مفعّلة ({p_active})" if p_active else "📦 كتالوج"
            pl_ar = p_skills[0].get("plugin_ar", pl)
            cat_md.append(f"| **`{pl}`** | {pl_ar} | {len(p_skills)} | {st_txt} | [عرض المهارات](./plugins/{pl}.md) |")

            pl_md = [
                f"# 📦 `{pl}` — {pl_ar}",
                "",
                f"- **القسم:** {icon} [{c['name_ar']}](../README.md) (`{c['name_en']}`)",
                f"- **عدد المهارات:** {len(p_skills)} | **الحالة:** {st_txt}",
                f"- **فتح في الداش بورد:** [عرض مهارات `{pl}` في لوحة التحكم]({PAGES_URL}#plugin={pl})",
                "",
                "[← العودة للقسم](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)",
                "",
                "## قائمة المهارات وشرح وظيفة كل مهارة قبل الاستعمال",
                "",
                "| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | الوصف الأصلي |",
                "| :--- | :--- | :--- | :--- |",
            ]
            for s in p_skills:
                en_s = (s["description"][:140] + "...") if len(s["description"]) > 140 else s["description"]
                pl_md.append(f"| **`{s['name']}`** | {s['summary_ar'].replace('|','/')} | {s['use_case_ar'].replace('|','/')} | {en_s.replace('|','/')} |")
            pl_md.extend([
                "",
                "## أمر جاهز للاستعانة بهذه الإضافة",
                "",
                "```text",
                f"أريد الاستعانة بمهارات إضافة {pl} ({pl_ar}) ضمن قسم {c['name_ar']} لمساعدتي في: [اكتب وصف مهمتك هنا]",
                "```",
                "",
            ])
            with open(os.path.join(p_dir, f"{pl}.md"), "w", encoding="utf-8") as f:
                f.write("\n".join(pl_md))

        cat_md.extend(["", "## 🔎 دليل سريع لوظيفة كل مهارة في القسم", ""])
        for pl in sorted(c_by_plug.keys()):
            p_skills = sorted(c_by_plug[pl], key=lambda x: x["name"])
            cat_md.append(f"### `{pl}` — {p_skills[0].get('plugin_ar', pl)} ({len(p_skills)})")
            cat_md.append("")
            for s in p_skills:
                badge = " ✅" if s["status"] == "active" else ""
                cat_md.append(f"- **`{s['name']}`**{badge}: {s['summary_ar']}")
            cat_md.append("")
        with open(os.path.join(c_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(cat_md))

    pl_index = [
        "# 🧩 دليل الإضافات الشامل (Plugins Directory)",
        "",
        f"> **ما هذا القسم؟** يجمع جميع الإضافات (**{catalog['meta']['total_plugins']} إضافة + المهارات المدمجة**) مع شرح مختصر بالعربية لكل إضافة ورابط مباشر لمهاراتها.",
        "",
        f"[🖥️ فتح دليل الإضافات في لوحة التحكم]({PAGES_URL}#tab=plugins) | [← الصفحة الرئيسية](../README.md) | [✅ المهارات المفعّلة](../00-active-skills/README.md)",
        "",
        "| الإضافة (Plugin) | الوظيفة بالعربية | القسم | المهارات | الحالة | الرابط |",
        "| :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    for item in sorted(plugins_summary, key=lambda x: (-x["active_count"], -x["skill_count"], x["plugin"])):
        st = f"✅ مفعّلة ({item['active_count']})" if item["active_count"] else "📦 كتالوج"
        pl_index.append(f"| **`{item['plugin']}`** | {item['plugin_ar']} | [{item['category_ar']}](../{item['category_folder']}/README.md) | {item['skill_count']} | {st} | [المهارات](../{item['github_file']}) |")
    with open(os.path.join(ROOT, "plugins", "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(pl_index) + "\n")

    max_count = max(c["skill_count"] for c in categories)
    root_md = [
        "# ⚡ مكتبة المهارات الشاملة (All Skills Library)",
        "",
        f"> **مكتبة مرجعية ذكية ومتجددة أسبوعياً** — تضم **{catalog['meta']['total_skills']:,} مهارة** عبر **{catalog['meta']['total_categories']} قسماً** و**{catalog['meta']['total_plugins']} إضافة**، مع **شرح لكل قسم** و**شرح مختصر بالعربية لوظيفة كل مهارة قبل الاستعمال**.",
        "",
        f"### 🖥️ [افتح لوحة التحكم التفاعلية المباشرة (Live Dashboard)]({PAGES_URL})",
        "",
        f"🔄 **التحديث التلقائي الأسبوعي:** مفعّل عبر GitHub Actions (كل يوم أحد الساعة 09:00 صباحاً بتوقيت السعودية) — [سجل التحديثات](./data/update_log.json) | [تشغيل تحديث فوري]({REPO_URL}/actions/workflows/weekly-update.yml)",
        "",
        "---",
        "",
        "## 📊 مؤشرات المكتبة",
        "",
        "| إجمالي المهارات | مفعّلة وجاهزة الآن | الأقسام والتصنيفات | الإضافات (Plugins) | آخر تحديث |",
        "| :---: | :---: | :---: | :---: | :---: |",
        f"| **{catalog['meta']['total_skills']:,}** | ✅ **{catalog['meta']['active_skills_count']}** | **{catalog['meta']['total_categories']}** | **{catalog['meta']['total_plugins']}** | `{now_utc.strftime('%Y-%m-%d')}` |",
        "",
        "## 🧭 دليل أقسام المكتبة (مطابق لتبويبات الداش بورد)",
        "",
        f"- 🖥️ **[لوحة التحكم التفاعلية المباشرة]({PAGES_URL})** — ابحث وصفّي وافهم وظيفة كل مهارة وانسخ أمر التشغيل بضغطة زر.",
        "- ✅ **[المهارات المفعّلة الآن](./00-active-skills/README.md)** — المهارات الجاهزة للاستخدام الفوري مع شرح وظيفة كل منها.",
        "- 🗂️ **[الأقسام الـ 15](#-الأقسام-والتصنيفات-15-قسما)** — لكل قسم مجلد مستقل يشرح نطاقه ومتى تستعين به وملفات إضافاته.",
        "- 🧩 **[دليل الإضافات (Plugins)](./plugins/README.md)** — فهرس الإضافات مع وظيفة كل إضافة بالعربية.",
        "- ➕ **[مهاراتك المخصصة (`custom-skills/`)](./custom-skills/README.md)** — أضف أي `SKILL.md` جديد هنا ليُدمج تلقائياً في التحديث الأسبوعي!",
        "- 📝 **[قوالب الأوامر والمهارات](./templates/PROMPT_TEMPLATES.md)** — قوالب استدعاء جاهزة وقالب [`SKILL_TEMPLATE.md`](./templates/SKILL_TEMPLATE.md).",
        "- 🗄️ **[ملفات البيانات JSON](./data/skills_catalog.json)** — بيانات كاملة ومنظمة جاهزة للربط البرمجي.",
        "",
        "---",
        "",
        "## ✅ المهارات المفعّلة الآن",
        "",
        "| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ |",
        "| :--- | :--- | :--- |",
    ]
    for s in active_skills:
        root_md.append(f"| **`{s['name']}`** | {s['summary_ar']} | {s['use_case_ar']} |")

    root_md.extend([
        "",
        "---",
        "",
        "## 🗂️ الأقسام والتصنيفات (15 قسماً)",
        "",
        "| # | القسم | شرح مختصر لنطاق القسم | المهارات | الإضافات | الداش بورد |",
        "| :---: | :--- | :--- | :---: | :---: | :---: |",
    ])
    for idx, c in enumerate(categories, start=1):
        icon = ICONS.get(c["icon"], "📦")
        root_md.append(f"| `{idx:02d}` | {icon} **[{c['name_ar']}](./{c['folder']}/README.md)** | {c['desc_ar']} | **{c['skill_count']}** | {c['plugin_count']} | [فتح]({PAGES_URL}#cat={c['id']}) |")

    root_md.extend([
        "",
        "---",
        "",
        "## 📈 توزيع المهارات عبر الأقسام",
        "",
        "```text",
    ])
    for c in sorted(categories, key=lambda x: -x["skill_count"]):
        blocks = max(1, round((c["skill_count"] / max_count) * 28))
        root_md.append(f"{c['id']:18s} | {'█' * blocks:<28s} {c['skill_count']:3d} skills ({c['plugin_count']:2d} plugins)")
    root_md.extend(["```", ""])

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(root_md))

    # Sync embedded compact payload into index.html & dashboard/index.html if markers exist
    cat_ids = [c["id"] for c in categories]
    compact_plugins = {p["plugin"]: p["plugin_ar"] for p in plugins_summary}
    rows = []
    for s in skills:
        st = 1 if s["status"] == "active" else (2 if s["status"] == "builtin_internal" else 0)
        en = s["description"]
        if len(en) > 190:
            en = en[:187].rstrip() + "..."
        rows.append([s["name"], s["plugin"], cat_ids.index(s["category"]), st, s["summary_ar"], s["use_case_ar"], en])

    compact_obj = {
        "meta": catalog["meta"],
        "categories": categories,
        "plugins_ar": compact_plugins,
        "skills": rows,
    }
    payload = json.dumps(compact_obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    for html_rel in ["index.html", os.path.join("dashboard", "index.html")]:
        hp = os.path.join(ROOT, html_rel)
        if os.path.exists(hp):
            txt = open(hp, encoding="utf-8").read()
            if "__CATALOG_DATA_START__" in txt:
                txt = re.sub(
                    r"// __CATALOG_DATA_START__.*?// __CATALOG_DATA_END__",
                    lambda _: f"// __CATALOG_DATA_START__\n    const CATALOG_DATA = {payload};\n    // __CATALOG_DATA_END__",
                    txt,
                    flags=re.S,
                )
                with open(hp, "w", encoding="utf-8") as f:
                    f.write(txt)

    print(f"SYNC COMPLETE: {len(skills)} skills ({new_total_added} newly added), updated {catalog['meta']['last_updated_utc']}")

if __name__ == "__main__":
    rebuild_all()
