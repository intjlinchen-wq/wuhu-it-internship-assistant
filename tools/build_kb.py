"""Build the transparent, snapshot-dated job dataset used by the Coze assistant.

All vacancy facts below were transcribed from publicly visible Zhaopin job-detail
pages on 2026-12-30. Editorial hints are kept in separate fields and are labelled
as suggestions in the generated knowledge file.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PROMPTS = ROOT / "prompts"
SNAPSHOT = "2026-12-30"
SOURCE = "智联招聘公开职位详情页"


def job(**kw):
    return kw


JOBS = [
    job(
        id="J01", title="机器人软件测试实习生", company="埃夫特智能机器人股份有限公司",
        industry="工业自动化/机器人", company_size="1000-9999人", district="鸠江区",
        job_type="实习", education="本科及以上", major="工科类", cohort="不限（页面未限届别）",
        headcount="未写明", schedule="10个月；5天/周", salary="未披露（页面打码）",
        benefits="未写明",
        duties="负责控制器功能、TPU端APP等机器人软件测试；根据设计文档编写测试用例和测试点思维导图，执行测试并提交报告；编写用户操作手册、软件配置说明和技术文档；参与软件版本迭代基础功能测试及新机型高级功能导入测试。",
        requirements="本科及以上，工科类专业；了解嵌入式系统测试原理和流程、软件工程和测试流程；有编程语言基础优先；积极主动、责任心强、抗压；实习期半年以上。",
        resume_hint="软件测试基础与测试用例设计、测试点思维导图、测试报告和技术文档；可补充嵌入式测试、Python/C基础与机器人控制器的学习项目。",
        url="https://www.zhaopin.com/jobdetail/CC406659880J40920816503.htm",
        caution="平台实习月数标10个月，正文写“实习期半年以上”，应以HR解释为准；页面未写届别。",
    ),
    job(
        id="J02", title="嵌入式软件测试实习生", company="中航华东光电有限公司",
        industry="航空光电/电子", company_size="300-499人（采集时平台标签）", district="弋江区",
        job_type="实习", education="硕士", major="电子类、计算机类相关", cohort="在校研一/研二",
        headcount="1人", schedule="6个月；5天/周", salary="未披露（页面打码）",
        benefits="提供实习证明；表现优秀可优先考虑留用",
        duties="理解项目软件需求，负责配置项级软件测试执行；参与航天、民机项目软件功能验证与测试；编写、整理和归档软件测试文档。",
        requirements="在校研一/研二电子类、计算机类相关硕士研究生；具备一定模电、数电基础，实践动手能力强；实习期最少半年、可长期，4–7月需较完整实习时间。",
        resume_hint="嵌入式软件测试、功能测试与系统测试、C基础、模电数电、航空航天/民机质量与文档规范；本科生应先解决硕士学历硬门槛。",
        url="https://www.zhaopin.com/jobdetail/CC239600020J40802843516.htm",
        caution="硕士且限在校研一/研二；4–7月完整实习时段的要求是否适用于当前投递，须问HR。",
    ),
    job(
        id="J03", title="产品开发工程师-（实习生）", company="联合汽车电子有限公司（UAES）",
        industry="汽车电子/新能源与半导体", company_size="1000-9999人", district="鸠江区",
        job_type="实习", education="硕士", major="电力电子、车辆工程、自动控制、电机、计算机科学、软件工程等相关", cohort="在读硕士研究生",
        headcount="未写明", schedule="至少3个月；每周至少3天（页面标3个月、3天/周）", salary="未披露（页面打码）",
        benefits="未写明",
        duties="协助车辆标定数据清洗、整理、统计与分析，搭建基础数据分析框架并输出可视化报告；运用AI编程工具、自动化开发工具参与轻量化代码开发、脚本编写与流程优化；协助数字化业务项目落地，整理资料、需求对接、功能测试、数据校验。",
        requirements="相关专业在读硕士；熟练掌握Python基础语法及Pandas、Numpy、Matplotlib，可独立完成基础数据清洗、统计分析、脚本编写；具备数据分析思维和AI编程工具应用能力；了解SQL、数据可视化、基础机器学习、前端轻量脚本者优先；良好沟通、团队合作与英语；至少3个月、每周至少3天。",
        resume_hint="Python数据分析项目（Pandas/NumPy/Matplotlib）、数据清洗到可视化报告、AI编程工具辅助脚本、需求/功能测试/数据校验；SQL和机器学习基础是加分项。",
        url="https://www.zhaopin.com/jobdetail/CC000260640J41036993604.htm",
        caution="明确要求在读硕士；本科生即使会Python也不满足学历硬门槛。",
    ),
    job(
        id="J04", title="实施工程师(实习生)", company="安徽新吾技科技有限公司",
        industry="工业软件/智能制造", company_size="20-99人", district="鸠江区",
        job_type="实习", education="本科", major="计算机、电子信息工程相关", cohort="2026届（页面明确）",
        headcount="1人", schedule="3个月；5天/周", salary="3000元/月实习补贴；出差有补贴",
        benefits="可转正、提供实习证明",
        duties="WMS/MES等工业软件项目实施：现场调研、需求分析、数据整理、用户培训、环境部署安装、上线支持、风险识别与方案设计，并跟进开发。AGV实施：路径及方案规划、调度软件部署、贴码调试、故障解决及维修。",
        requirements="计算机、电子信息工程相关专业，2026届实习生；实习补贴3000元/月；需要能接受出差，出差有补贴；页面另列计算机软件、互联网、计算机硬件行业经验为加分项。",
        resume_hint="WMS/MES实施流程、需求调研、用户培训、SQL/数据库基础、项目交付文档、AGV/工业软件认知；简历可突出沟通、数据整理与实施项目练习。",
        url="https://www.zhaopin.com/jobdetail/CC1309861230J40786096105.htm",
        caution="页面明确2026届；在快照日2026-12-30已可能过期或届别不符，不能直接当作可投的2027届实习。",
    ),
    job(
        id="J05", title="前端开发实习生（提供住宿，一对一带训）", company="海通安恒科技股份有限公司",
        industry="软件/IT服务、产业互联网平台", company_size="1000-9999人", district="鸠江区",
        job_type="实习", education="硕士", major="计算机相关", cohort="未写明",
        headcount="2人", schedule="6个月；6天/周", salary="未披露（页面打码）",
        benefits="标题注明提供住宿、一对一带训",
        duties="在顾问指导下完成程序测试、简单程序编写；岗位标签为Vue前端开发。",
        requirements="实习生岗，计算机相关专业；会Java、Vue框架、数据库知识等计算机专业必备知识；页面实际学历栏为硕士。",
        resume_hint="Vue/Java基础、数据库知识、前端练习项目和软件测试；需先确认硕士门槛及每周6天的强度能否接受。",
        url="https://www.zhaopin.com/jobdetail/CCL1311123450J40789207403.htm",
        caution="页面学历为硕士；每周6天×6个月是强时间约束；住宿带训只来自标题，具体条件未写明。",
    ),
    job(
        id="J06", title="数据标注实习生", company="酷哇科技有限公司",
        industry="人工智能", company_size="1000-9999人（采集时平台标签）", district="鸠江区",
        job_type="实习", education="本科", major="未限定专业", cohort="未写明",
        headcount="100人", schedule="6个月；5天/周", salary="未披露（页面打码）",
        benefits="未写明",
        duties="参与数据收集和整理，确保数据质量与准确性；使用数据处理工具进行数据分析、归类；协助团队按时交付数据项目；解决数据处理过程中的问题；学习并应用新的数据处理技术。岗位标签含图像标注。",
        requirements="本科；较强数据敏感度；熟悉数据处理与分析工具及操作技能；团队合作和沟通；对数据处理有热情、愿意学新知识；细心、责任心强、耐心。",
        resume_hint="数据标注规范与质检、数据清洗与归类、Excel/表格整理、基础Python或SQL练习、数据质量检查；可把课程作业或小工具整理成能说明“准确率/一致性/问题复盘”的项目。",
        url="https://www.zhaopin.com/jobdetail/CC451904230J40752714416.htm",
        caution="平台招100人、实习6个月；岗位是数据标注/处理，不是模型算法、模型评测或提示词工程岗；是否仍开放及薪资需核实。",
    ),
    job(
        id="J07", title="实习生实施工程师", company="上海腾钧信息科技有限公司",
        industry="软件/IT服务", company_size="20-99人", district="鸠江区",
        job_type="实习", education="学历不限", major="计算机相关专业", cohort="未写明",
        headcount="5人", schedule="3个月；5天/周", salary="未披露（页面打码）",
        benefits="可转正、提供实习证明",
        duties="岗位标签为软件实施；该页面公开正文只列出任职要求，未展示更完整岗位职责。",
        requirements="至少熟悉一种常用UI工具，如AXURE、PIXSO等；计算机相关专业；系统化逻辑思维、学习能力、文字表达能力；较强沟通意识与能力；一定观察和分析能力。",
        resume_hint="Axure/Pixso原型作品、需求与流程梳理、软件实施/技术支持、用户沟通和文档；零经验可先做一份小型系统原型作为可展示作业。",
        url="https://www.zhaopin.com/jobdetail/CCL1285291420J40730706811.htm",
        caution="学历不限不等于零门槛：仍要求计算机相关专业并熟悉至少一种UI工具；行业/方向为软件实施，不是算法或模型评测。",
    ),
    job(
        id="J08", title="实施工程师（政务软件-安徽）", company="太极华青信息系统有限公司",
        industry="政务软件/IT服务", company_size="1000-9999人", district="鸠江区",
        job_type="实习（平台标签）", education="本科及以上", major="会计专业或计算机相关", cohort="未写明",
        headcount="未写明", schedule="6个月；5天/周", salary="未披露（页面打码）",
        benefits="页面列可转正、提供实习证明；福利标签含五险一金、餐补、通讯补助、带薪年假、定期体检、绩效奖金、周末双休",
        duties="负责软件产品、软件项目的实施及应用推广；软件产品和项目的安装调试；软件项目后期日常维护。标签涉及ERP、项目管理、需求分析。",
        requirements="会计专业或计算机相关，本科及以上，但正文同时写“3年以上相关工作经验”；熟悉SQL Server、Sybase、Oracle等数据库并熟练编写SQL脚本；熟悉B/S结构；良好人际与交流能力；能接受短期出差；财会相关软件实施/维护经验优先。",
        resume_hint="实施工程师流程、数据库与SQL查询、B/S架构基础、需求沟通和用户培训；会计/财务知识或ERP认知可作为差异化补充。",
        url="https://www.zhaopin.com/jobdetail/CC000093597J00105086509.htm",
        caution="平台职位类型为实习且标题/正文出现可转正、实习证明，但任职资格要求“3年以上相关工作经验”，存在明显口径冲突；应届本科生必须在投递前向HR确认。",
    ),
    job(
        id="J09", title="机器人数据采集工程师", company="安徽华智天成科技有限公司",
        industry="工业自动化/机器人、人工智能", company_size="300-499人", district="湾沚区",
        job_type="实习", education="中专及以上", major="计算机相关专业", cohort="实习生、应届毕业生优先",
        headcount="页面字段1人；正文写30+（冲突）", schedule="1个月；5天/周（页面字段）", salary="未披露（页面打码）",
        benefits="未写明",
        duties="按方案执行机器人数据采集，保证数据完整、同步、无异常；实时监控设备状态并处理采集故障；记录场景、参数、环境、异常等元数据。场景包括工业机器人抓取/装配/力控、服务或人形机器人动作/交互/导航、人机交互语音/视觉/行为数据。",
        requirements="中专及以上学历，不限经验；计算机相关专业；实习生、应届毕业生优先；正文写招聘人数30+。",
        resume_hint="数据采集与标注、元数据记录、设备异常排查、表格化质检报告、机器人/语音/视觉数据基础认知；可主动说明愿意从一线采集工作做起。",
        url="https://www.zhaopin.com/jobdetail/CCL1520699680J40833675911.htm",
        caution="同一页面顶部“招1人”与正文“招聘人数30+”不一致；学历门槛低但岗位是一线数据采集，未必等同软件开发或模型评测；页面字段与正文是否更新须核实。",
    ),
    job(
        id="J10", title="见习技术员[芜湖]", company="芜湖明捷信息技术有限公司",
        industry="软件/IT服务", company_size="20-99人", district="鸠江区",
        job_type="见习技术员（非“实习”标签，正文面向应届毕业生）", education="大专及以上", major="通信、电子工程、自动化、计算机等相关", cohort="应届毕业生",
        headcount="2人", schedule="未标实习月数/每周天数；页面写周一至周五、周六半天", salary="未披露（页面打码）",
        benefits="福利标签：五险一金、绩效奖金、加班补助、全勤奖、交通补助、餐补、通讯补助、带薪年假",
        duties="协助网络及设备维护、管理、故障排除；协助软硬件和桌面系统日常维护；维护局域网、广域网；安装维护计算机、服务器系统软件和应用软件；协助排查软硬件故障、做好记录、定期制作系统运行报告；维护数据中心并备份系统数据。",
        requirements="通信、电子工程、自动化、计算机等相关专业，大专及以上学历应届毕业生；熟悉计算机软硬件安装、调试、故障排除；了解局域网维护和网络安全，能协助搭建和维护网络设备；熟练使用Windows、Server2000/2003等维护服务器；工作时间周一至周五、周六半天。",
        resume_hint="IT技术支持/桌面运维、局域网与网络排障、Windows与服务器管理、备份及运行报告；可准备网络基础、 troubleshoot工单记录、系统安装等练习。",
        url="https://www.zhaopin.com/jobdetail/CC540777725J00165737005.htm",
        caution="平台职位类型不是实习，而是“见习技术员”，要求应届生并写有五险一金；本科生若在找在校实习，不应把它当作实习，需确认是否接受在校生、每周到岗和转正安排。",
    ),
    job(
        id="J11", title="数据中心（设施）运维实习生", company="北京铂维科技有限公司",
        industry="云计算/数据中心", company_size="300-499人", district="弋江区",
        job_type="实习生（页面有立即投递入口；未明确标“实习”字段）", education="中专/中技（页面）", major="工科专业优先", cohort="要求27年毕业生",
        headcount="未写明", schedule="未写明", salary="未披露（页面打码）",
        benefits="未写明",
        duties="页面标签为IDC/机房运维；正文仅说明招聘范围为全国数据中心，未展开具体职责。",
        requirements="招聘范围为全国数据中心；要求27年毕业生，工科专业优先；必须取得低压或高压或制冷特种作业证其中之一。页面经验要求为不限，学历为中专/中技。",
        resume_hint="数据中心基础设施运维、电气/暖通/制冷或低压高压电工证、工单与巡检记录；若无特种作业证，应先规划取证，而不是包装成已有技能。",
        url="https://www.zhaopin.com/jobdetail/CCL1493384030J40954446008.htm",
        caution="虽标题写实习，但硬条件包括2027届、工科优先以及必须持低压/高压/制冷特种作业证之一，且可能在全国数据中心轮岗；需确认具体地点、班次和在校生适配。",
    ),
]


TEXT_FIELDS = [
    "id", "title", "company", "industry", "company_size", "district", "job_type",
    "education", "major", "cohort", "headcount", "schedule", "salary", "benefits",
    "duties", "requirements", "resume_hint", "caution", "url",
]


def as_row(j):
    row = {k: j[k] for k in TEXT_FIELDS}
    row["city"] = "芜湖"
    row["snapshot_date"] = SNAPSHOT
    row["source"] = SOURCE
    return row


def knowledge_text(jobs):
    # Coze 的 top_k 上限是 10。为了让 11 个岗位全部能被一次召回，
    # 把同为“硕士及以上”硬门槛的 J02、J03 放在同一个检索分段（仍各自保留完整字段）。
    # 在 Coze 的 Custom segmentation 中以 ### 作为分段标识，共得到 10 段。
    lines = []
    for j in jobs:
        first = j["id"] == "J01"
        same_segment = j["id"] == "J03"
        if first:
            lines += [
                f"### {j['id']}",
                "资料总览：芜湖IT实习岗位库（11条岗位、10个检索分段）。",
                f"快照日期：{SNAPSHOT}。来源：招聘平台公开职位详情页，采集时页面可公开访问。",
                "使用边界：历史页面快照，不是实时招聘系统；未披露的薪资、名额、福利或条件不得猜测。",
                "字段说明：含页面字段、公开正文摘要、资料异常提示与编辑整理的简历建议；简历建议不是招聘方承诺。",
                "分段说明：J02与J03均为硕士岗，合并在同一个检索分段中，两个岗位仍为独立条目。",
                "",
            ]
        elif same_segment:
            lines += ["", "━━━ 同段第二岗：J03（硕士岗）━━━"]
        else:
            lines += [f"### {j['id']}"]
        lines += [
            f"岗位编号：{j['id']}",
            f"岗位名称：{j['title']}",
            f"公司：{j['company']}",
            f"城市与区：芜湖市{j['district']}",
            f"岗位类型：{j['job_type']}",
            f"平台学历要求：{j['education']}",
            f"专业要求：{j['major']}",
            f"经验或届别要求：{j['cohort']}",
            f"招聘人数：{j['headcount']}",
            f"每周到岗与实习时长：{j['schedule']}",
            f"薪资/补贴：{j['salary']}",
            f"福利或实习证明：{j['benefits']}",
            f"行业与公司规模（平台标签）：{j['industry']}；{j['company_size']}",
            f"岗位职责摘要：{j['duties']}",
            f"任职要求摘要：{j['requirements']}",
            f"简历方向建议（编辑整理，不是招聘方承诺）：{j['resume_hint']}",
            f"资料边界与异常提示：{j['caution']}",
            f"原始来源：{j['url']}",
            "",
        ]
        if j["id"] == "J06":
            lines += [
                "检索别名（整理者从字段派生，不是招聘方新增要求）：数据标注、数据标注实习生、低门槛、本科可报、专业不限、6个月、每周5天。",
                "",
            ]
    return "\n".join(lines)


def main():
    DATA.mkdir(exist_ok=True)
    PROMPTS.mkdir(exist_ok=True)
    rows = [as_row(j) for j in JOBS]
    cols = ["id", "title", "company", "city", "district", "industry", "company_size",
            "job_type", "education", "major", "cohort", "headcount", "schedule", "salary",
            "benefits", "duties", "requirements", "resume_hint", "caution", "url", "source", "snapshot_date"]
    with (DATA / "jobs.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    (DATA / "jobs.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA / "knowledge_base.txt").write_text(knowledge_text(JOBS), encoding="utf-8")
    summary = {
        "snapshot_date": SNAPSHOT,
        "source": SOURCE,
        "jobs_total": len(JOBS),
        "by_job_type": {
            "internship_tag": [j["id"] for j in JOBS if "实习" in j["job_type"]],
            "trainee_not_internship": ["J10"],
        },
        "hard_barriers": {
            "master_required": ["J02", "J03", "J05"],
            "explicit_cohort_or_year": {"J04": "2026届", "J11": "27年毕业生", "J02": "在校研一/研二"},
            "certificate_required": ["J11"],
            "conflicting_fields": ["J08", "J09"],
        },
        "salary_fields": {j["id"]: j["salary"] for j in JOBS},
        "note": "招聘事实为公开页面快照，非实时核验；薪资未披露不代表无薪。",
    }
    (DATA / "coverage.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"jobs": len(JOBS), "kb_chars": len(knowledge_text(JOBS)), "csv": str(DATA / "jobs.csv")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
