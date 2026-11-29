import streamlit as st
import pandas as pd
import random
import json
import os
from datetime import datetime

# --- CẤU HÌNH TRANG STREAMLIT ---
st.set_page_config(
    page_title="Tiếng Trung Công Xưởng 🌸",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CSS GIAO DIỆN PASTEL NỮ TÍNH, MỀM MẠI, DỄ THƯƠNG ---
st.markdown("""
<style>
    /* 1. ẨN HOÀN TOÀN HEADER & GIAO DIỆN MẶC ĐỊNH */
    #MainMenu {visibility: hidden; display: none !important;}
    header[data-testid="stHeader"] {visibility: hidden; display: none !important;}
    footer {visibility: hidden; display: none !important;}
    [data-testid="stToolbar"] {visibility: hidden; display: none !important;}
    [data-testid="stDecoration"] {visibility: hidden; display: none !important;}
    [data-testid="stStatusWidget"] {visibility: hidden; display: none !important;}

    /* 2. BACKGROUND GRADIENT PASTEL HỒNG PHẤN & KEM ĐÀO MỘNG MƠ */
    .stApp {
        background: linear-gradient(140deg, #FFF1F5 0%, #FDF4FF 30%, #FFF7ED 65%, #F0FDF4 100%);
        background-attachment: fixed;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    }

    /* 3. KHUNG TRUNG TÂM MOBILE-FIRST */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        padding-left: 1.1rem;
        padding-right: 1.1rem;
        max-width: 680px;
        margin: auto;
    }

    /* 4. TIÊU ĐỀ NỮ TÍNH, THANH LỊCH & NGỌT NGÀO */
    .hero-title-box {
        text-align: center;
        padding: 20px 10px 14px 10px;
        margin-bottom: 12px;
    }
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: linear-gradient(135deg, #FFE4E6 0%, #FCE7F3 100%);
        color: #BE185D;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.8px;
        padding: 5px 16px;
        border-radius: 999px;
        box-shadow: 0 2px 8px rgba(244, 63, 94, 0.12);
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 30px;
        font-weight: 800;
        letter-spacing: 0.5px;
        color: #881337;
        margin: 0;
        text-shadow: 0 2px 10px rgba(136, 19, 55, 0.08);
    }
    .hero-subtitle {
        font-size: 13.5px;
        color: #9D174D;
        margin-top: 6px;
        margin-bottom: 0;
        font-weight: 500;
        opacity: 0.85;
    }

    /* 5. Ô NHẬP LIỆU BO TRÒN MỀM MẠI */
    div[data-testid="stTextInput"] input {
        border-radius: 20px !important;
        border: 1.5px solid #FBCFE8 !important;
        background: rgba(255, 255, 255, 0.9) !important;
        padding: 10px 18px !important;
        color: #4C0519 !important;
        box-shadow: 0 2px 8px rgba(244, 63, 94, 0.04) !important;
        transition: all 0.25s ease !important;
    }
    div[data-testid="stTextInput"] input:focus {
        border-color: #F43F5E !important;
        box-shadow: 0 0 0 3px rgba(244, 63, 94, 0.15) !important;
    }

    /* 6. NÚT DÀN HÀNG NGANG PASTEL HỒNG DỊU DÀNG */
    div[data-testid="stRadio"] > div {
        display: flex;
        flex-direction: row;
        flex-wrap: wrap;
        gap: 8px;
    }
    div[data-testid="stRadio"] label {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(8px);
        padding: 8px 18px;
        border-radius: 22px;
        border: 1.5px solid #FCE7F3;
        cursor: pointer;
        font-weight: 600;
        font-size: 13.5px;
        color: #9D174D;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
        margin: 0 !important;
        box-shadow: 0 2px 8px rgba(244, 63, 94, 0.05);
    }
    div[data-testid="stRadio"] label:hover {
        background: #FFF1F2;
        border-color: #FDA4AF;
        color: #BE123C;
        transform: translateY(-1.5px);
        box-shadow: 0 4px 14px rgba(244, 63, 94, 0.12);
    }

    /* 7. FLASHCARD 3D PASTEL NỮ TÍNH */
    .flashcard-wrapper {
        perspective: 1200px;
        margin: 14px auto;
        width: 100%;
    }
    .flashcard-toggle {
        display: none;
    }
    .flashcard-inner {
        position: relative;
        width: 100%;
        min-height: 380px;
        transition: transform 0.6s cubic-bezier(0.4, 0.2, 0.2, 1);
        transform-style: preserve-3d;
        cursor: pointer;
        user-select: none;
        -webkit-tap-highlight-color: transparent;
    }
    .flashcard-toggle:checked + .flashcard-inner {
        transform: rotateY(180deg);
    }
    .flashcard-face {
        position: absolute;
        width: 100%;
        height: 100%;
        min-height: 380px;
        backface-visibility: hidden;
        -webkit-backface-visibility: hidden;
        border-radius: 28px;
        padding: 26px 24px;
        box-shadow: 0 14px 35px rgba(244, 63, 94, 0.09), 0 4px 12px rgba(251, 113, 133, 0.05);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-sizing: border-box;
    }

    /* MẶT TRƯỚC: HỒNG PASTEL PHA TÍM NHẸ DỄ THƯƠNG */
    .flashcard-front {
        background: linear-gradient(145deg, #FFF5F7 0%, #FAF5FF 100%);
        border: 2px solid #FBCFE8;
        text-align: center;
        align-items: center;
        justify-content: center;
        backdrop-filter: blur(10px);
    }

    /* MẶT SAU: KEM TRẮNG SỨ VIỀN ĐÀO MỀM MẠI */
    .flashcard-back {
        background: rgba(255, 255, 255, 0.97);
        border: 2px solid #FED7AA;
        transform: rotateY(180deg);
        overflow-y: auto;
        text-align: left;
        backdrop-filter: blur(10px);
    }

    .chinese-word {
        font-size: 52px;
        font-weight: 800;
        color: #881337;
        margin: 0;
        line-height: 1.2;
        letter-spacing: 1.5px;
    }
    .pinyin-word {
        font-size: 22px;
        color: #BE185D;
        margin-top: 8px;
        font-weight: 500;
        letter-spacing: 0.5px;
    }

    /* 8. NÚT STREAMLIT BO TRÒN DỄ THƯƠNG */
    div.stButton > button {
        border-radius: 22px !important;
        font-weight: 600 !important;
        padding: 8px 18px !important;
        transition: all 0.2s ease !important;
        border: 1.5px solid #FCE7F3 !important;
        box-shadow: 0 2px 8px rgba(244, 63, 94, 0.06) !important;
    }
    div.stButton > button:hover {
        transform: translateY(-1.5px) !important;
        box-shadow: 0 4px 14px rgba(244, 63, 94, 0.15) !important;
    }
    button[kind="primary"] {
        background: linear-gradient(135deg, #FB7185 0%, #F43F5E 100%) !important;
        border: none !important;
        color: #FFFFFF !important;
    }
    button[kind="primary"]:hover {
        background: linear-gradient(135deg, #F43F5E 0%, #E11D48 100%) !important;
    }

    /* 9. KHUNG THẺ TỪ MỤC LỤC CHI TIẾT */
    .vocab-card {
        background: rgba(255, 255, 255, 0.94);
        backdrop-filter: blur(8px);
        border: 1.5px solid #FCE7F3;
        border-radius: 24px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 6px 20px rgba(244, 63, 94, 0.06);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .vocab-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 26px rgba(244, 63, 94, 0.12);
        border-color: #FBCFE8;
    }
    .vocab-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .vocab-card-title {
        font-size: 28px;
        font-weight: 800;
        color: #881337;
        margin: 0;
    }
    .vocab-card-pinyin {
        font-size: 16px;
        color: #BE185D;
        margin-top: 2px;
        margin-bottom: 10px;
        font-style: italic;
    }
    .vocab-card-meaning {
        font-size: 16px;
        font-weight: 700;
        color: #059669;
        margin-bottom: 10px;
    }
    .vocab-card-colloc {
        font-size: 14px;
        color: #475569;
        line-height: 1.6;
    }
    .vocab-card-example {
        background: #FFF7ED;
        border-left: 3.5px solid #FB923C;
        border-radius: 12px;
        padding: 10px 14px;
        margin-top: 10px;
        font-size: 13.5px;
        color: #9A3412;
        line-height: 1.55;
    }

    .colloc-item {
        background-color: #FFF1F2;
        border-left: 3px solid #FB7185;
        padding: 6px 12px;
        margin: 5px 0;
        border-radius: 10px;
        font-size: 13.5px;
        color: #4C0519;
    }
    .example-box {
        background-color: #FFF7ED;
        border-radius: 14px;
        padding: 11px 14px;
        margin-top: 10px;
        font-size: 13px;
        color: #9A3412;
        line-height: 1.55;
    }

    /* THANH TIẾN ĐỘ PASTEL */
    div[data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #F472B6 0%, #FB7185 100%) !important;
        border-radius: 99px !important;
    }
</style>
""", unsafe_allow_html=True)

# --- DỮ LIỆU TỔNG 64 TỪ CỐT LÕI (BUỔI 1: 26 TỪ, BUỔI 2: 18 TỪ & BUỔI 3: 20 TỪ) ---
VOCAB_DATA = [
    # ==================== BUỔI 1: SƠ ĐỒ & BỘ PHẬN NHÀ MÁY (26 TỪ) ====================
    {
        "id": 1, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "工厂", "pinyin": "gōngchǎng", "meaning": "nhà máy, công xưởng",
        "collocations": ["参观工厂 (cānguān gōngchǎng) — tham quan nhà máy", "工厂规模 (gōngchǎng guīmó) — quy mô nhà xưởng", "现代化工厂 (xiàndàihuà gōngchǎng) — nhà máy hiện đại"],
        "example": "欢迎各位领导来我们工厂参观考察。(Huānyíng gèwèi lǐngdǎo lái wǒmen gōngchǎng cānguān kǎochá.) — Hoan nghênh các vị lãnh đạo đến tham quan khảo sát nhà máy chúng tôi."
    },
    {
        "id": 2, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "车间", "pinyin": "chējiān", "meaning": "phân xưởng sản xuất",
        "collocations": ["生产车间 (shēngchǎn chējiān) — phân xưởng sản xuất", "无尘车间 (wúchén chējiān) — phòng sạch", "总装车间 (zǒngzhuāng chējiān) — xưởng lắp ráp tổng"],
        "example": "进入生产车间之前，所有人必须戴好安全帽。(Jìnrù shēngchǎn chējiān zhīqián, suǒyǒu rén bìxū dài hǎo ānquánmào.) — Trước khi vào xưởng sản xuất, tất cả mọi người phải đội mũ bảo hộ."
    },
    {
        "id": 3, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "办公大楼", "pinyin": "bàngōng dàlóu", "meaning": "tòa nhà văn phòng hành chính",
        "collocations": ["行政大楼 (xíngzhèng dàlóu) — tòa nhà hành chính", "佩戴厂牌 (pèidài chǎngpái) — đeo thẻ công xưởng", "总经办 (zǒngjīngbàn) — văn phòng tổng giám đốc"],
        "example": "行政部门都在这栋办公大楼里面办公。(Xíngzhèng bùmén dōu zài zhè dòng bàngōng dàlóu lǐmiàn bàngōng.) — Các bộ phận hành chính đều làm việc trong tòa văn phòng này."
    },
    {
        "id": 4, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "仓库", "pinyin": "cāngkù", "meaning": "kho bãi, nhà kho",
        "collocations": ["原料仓库 (yuánliào cāngkù) — kho nguyên liệu", "成品仓库 (chéngpǐn cāngkù) — kho thành phẩm", "月底盘点 (yuèdǐ pándiǎn) — kiểm kê kho cuối tháng"],
        "example": "原料仓库在工厂东侧，靠近卸货平台。(Yuánliào cāngkù zài gōngchǎng dōng cè, kàojìn xièhuò píngtái.) — Kho nguyên liệu nằm ở phía đông nhà máy, sát ngay sàn bốc dỡ hàng."
    },
    {
        "id": 5, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "设备", "pinyin": "shèbèi", "meaning": "thiết bị, máy móc",
        "collocations": ["先进设备 (xiānjìn shèbèi) — thiết bị tiên tiến", "自动化设备 (zìdònghuà shèbèi) — thiết bị tự động hóa", "数控机床 (shùkòng jīchuáng) — máy gia công CNC"],
        "example": "车间里大部分生产设备都是从德国引进的。(Chējiān lǐ dà bùfen shēngchǎn shèbèi dōu shì cóng Déguó yǐnjìn de.) — Phần lớn thiết bị trong xưởng đều được nhập khẩu từ Đức."
    },
    {
        "id": 6, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "流水线", "pinyin": "liúshuǐxiàn", "meaning": "dây chuyền sản xuất lắp ráp",
        "collocations": ["自动化流水线 (zìdònghuà liúshuǐxiàn) — dây chuyền tự động", "流水线作业 (liúshuǐxiàn zuòyè) — thao tác trên chuyền", "流水线装配 (liúshuǐxiàn zhuāngpèi) — lắp ráp trên dây chuyền"],
        "example": "目前一号车间拥有八条全自动流水线。(Mùqián yī hào chējiān yōngyǒu bā tiáo quán zìdòng liúshuǐxiàn.) — Hiện tại xưởng số 1 sở hữu 8 dây chuyền tự động hóa hoàn toàn."
    },
    {
        "id": 7, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "生产部", "pinyin": "shēngchǎn bù", "meaning": "bộ phận sản xuất",
        "collocations": ["安排生产 (ānpái shēngchǎn) — bố trí lịch sản xuất", "生产能力 (shēngchǎn nénglì) — năng lực sản xuất", "生产进度 (shēngchǎn jìndù) — tiến độ sản xuất"],
        "example": "生产部主要负责按照订单保质保量完成任务。(Shēngchǎn bù zhǔyào fùzé ànzhào dìngdān bǎozhì bǎoliàng wánchéng rènwù.) — Bộ phận sản xuất phụ trách hoàn thành đơn hàng bảo đảm chất và lượng."
    },
    {
        "id": 8, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "生产主管", "pinyin": "shēngchǎn zhǔguǎn", "meaning": "chủ quản sản xuất",
        "collocations": ["车间主管 (chējiān zhǔguǎn) — chủ quản xưởng", "布置任务 (bùzhì rènwù) — giao nhiệm vụ sản xuất", "开早会 (kāi zǎohuì) — họp giao ban sáng"],
        "example": "生产主管正在和产线组长开早会。(Shēngchǎn zhǔguǎn zhèngzài hé chǎnxiàn zǔzhǎng kāi zǎohuì.) — Chủ quản sản xuất đang họp giao ban sáng với các tổ trưởng chuyền."
    },
    {
        "id": 9, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "产线组长", "pinyin": "chǎnxiàn zǔzhǎng", "meaning": "tổ trưởng chuyền sản xuất",
        "collocations": ["车间组长 (chējiān zǔzhǎng) — tổ trưởng xưởng", "巡视产线 (xúnshì chǎnxiàn) — đi tuần kiểm chuyền", "跟催进度 (gēncuī jìndù) — đôn đốc tiến độ"],
        "example": "产线组长负责管理现场作业员并监督产量。(Chǎnxiàn zǔzhǎng fùzé guǎnlǐ xiànchǎng zuòyèyuán bìng jiāndū chǎnliàng.) — Tổ trưởng chuyền quản lý công nhân và giám sát sản lượng."
    },
    {
        "id": 10, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "作业员", "pinyin": "zuòyèyuán", "meaning": "công nhân thao tác trực tiếp, thợ đứng chuyền",
        "collocations": ["一线作业员 (yīxiàn zuòyèyuán) — công nhân tuyến đầu", "操作规程 (cāozuò guīchéng) — quy trình thao tác", "严格遵守 (yángé zūnshǒu) — tuân thủ nghiêm ngặt"],
        "example": "作业员在工位上必须严格遵守操作规程。(Zuòyèyuán zài gōngwèi shàng bìxū yángé zūnshǒu cāozuò guīchéng.) — Công nhân tại vị trí làm việc bắt buộc phải tuân thủ nghiêm quy trình."
    },
    {
        "id": 11, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "品质部", "pinyin": "pǐnzhì bù", "meaning": "bộ phận quản lý chất lượng (QC/QA)",
        "collocations": ["品质主管 (pǐnzhì zhǔguǎn) — chủ quản chất lượng", "严格把关 (yángé bǎguān) — kiểm soát chặt chẽ", "不良品 (bùliángpǐn) — hàng phế phẩm, hàng lỗi"],
        "example": "如果品质部判定不合格，货物绝对不能出厂。(Rúguǒ pǐnzhì bù pàndìng bù hégé, huòwù juéduì bùnéng chūchǎng.) — Nếu bộ phận QC đánh giá không đạt, hàng tuyệt đối không được xuất xưởng."
    },
    {
        "id": 12, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "质检员", "pinyin": "zhìjiǎnyuán", "meaning": "nhân viên kiểm tra chất lượng (QC)",
        "collocations": ["巡检 (xúnjiǎn) — đi tuần tra kiểm tra", "首件确认 (shǒujiàn quèrèn) — duyệt mẫu sản phẩm đầu", "检验报告 (jiǎnyàn bàogào) — báo cáo kiểm phẩm"],
        "example": "质检员正在产线上抽检产品的外观和尺寸。(Zhìjiǎnyuán zhèngzài chǎnxiàn shàng chōujiǎn chǎnpǐn de wàiguān hé chǐcùn.) — Nhân viên QC đang rút mẫu kiểm tra ngoại quan và kích thước trên chuyền."
    },
    {
        "id": 13, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "工程部", "pinyin": "gōngchéng bù", "meaning": "bộ phận kỹ thuật, công trình",
        "collocations": ["设备工程师 (shèbèi gōngchéngshī) — kỹ sư thiết bị", "改善工艺 (gǎishàn gōngyì) — cải tiến công nghệ", "技术支持 (jìshù zhīchí) — hỗ trợ mặt kỹ thuật"],
        "example": "工程部负责制定新产品的作业指导书。(Gōngchéng bù fùzé zhìdìng xīn chǎnpǐn de zuòyè zhǐdǎoshū.) — Phòng kỹ thuật phụ trách soạn thảo tài liệu SOP cho sản phẩm mới."
    },
    {
        "id": 14, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "技术员", "pinyin": "jìshùyuán", "meaning": "kỹ thuật viên (chỉnh máy, bảo trì khuôn)",
        "collocations": ["现场调机 (xiànchǎng tiáojī) — căn chỉnh máy hiện trường", "维修模具 (wéixiū mójù) — sửa chữa khuôn", "排除故障 (páichú gùzhàng) — khắc phục sự cố máy"],
        "example": "机台出现故障，技术员马上过来调机。(Jītái chūxiàn gùzhàng, jìshùyuán mǎshàng guòlái tiáojī.) — Máy móc gặp sự cố, kỹ thuật viên lập tức qua căn chỉnh máy."
    },
    {
        "id": 15, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "生管部", "pinyin": "shēngguǎn bù", "meaning": "bộ phận sinh quản (PMC - Kế hoạch & Điều độ)",
        "collocations": ["生管排产 (shēngguǎn páichǎn) — sinh quản lên lịch sản xuất", "核对交期 (héduì jiāoqī) — đối chiếu hạn giao hàng", "产能评估 (chánnéng pínggū) — đánh giá năng suất xưởng"],
        "example": "生管部正在根据订单安排下周的排产计划。(Shēngguǎn bù zhèngzài gēnjù dìngdān ānpái xià zhōu de páichǎn jìhuà.) — Phòng sinh quản đang sắp xếp lịch sản xuất tuần tới theo đơn hàng."
    },
    {
        "id": 16, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "采购部", "pinyin": "cǎigòu bù", "meaning": "bộ phận thu mua",
        "collocations": ["寻找供应商 (xúnzhǎo gōngyìngshāng) — tìm nhà cung cấp", "询价采购 (xúnjià cǎigòu) — hỏi giá thu mua", "采购订单 (cǎigòu dìngdān) — đơn đặt mua hàng (PO)"],
        "example": "物料短缺时，采购部要第一时间催促供应商交货。(Wùliào duǎnquē shí, cǎigòu bù yào dì-yī shíjiān cuīcù gōngyìngshāng jiāohuò.) — Khi thiếu vật tư, phòng thu mua phải giục nhà cung cấp giao hàng ngay."
    },
    {
        "id": 17, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "仓管员", "pinyin": "cāngguǎnyuán", "meaning": "thủ kho, nhân viên quản lý kho",
        "collocations": ["办理入库 (bànlǐ rùkù) — làm thủ tục nhập kho", "核对库存 (héduì kùcún) — đối chiếu lượng tồn kho", "库存报表 (kùcún bàobiǎo) — báo cáo tồn kho"],
        "example": "仓管员核对送货单后才办理原材料入库。(Cāngguǎnyuán héduì sònghuòdān hòu cái bànlǐ yuáncáiliào rùkù.) — Thủ kho đối chiếu phiếu giao hàng xong mới làm thủ tục nhập kho."
    },
    {
        "id": 18, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "物料员", "pinyin": "wùliàoyuán", "meaning": "nhân viên tiếp liệu, cấp phát vật tư",
        "collocations": ["凭单领料 (píngdān lǐngliào) — lĩnh liệu theo phiếu", "现场配送 (xiànchǎng pèisòng) — phát vật tư tại chỗ", "领料单 (lǐngliàodān) — phiếu lĩnh vật tư"],
        "example": "产线物料员拿着领料单去仓库领配件。(Chǎnxiàn wùliàoyuán názhe lǐngliàodān qù cāngkù lǐng pèijiàn.) — Nhân viên tiếp liệu của chuyền cầm phiếu lĩnh liệu lên kho nhận linh kiện."
    },
    {
        "id": 19, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "研发部", "pinyin": "yánfā bù", "meaning": "bộ phận nghiên cứu và phát triển (R&D)",
        "collocations": ["研发中心 (yánfā zhōngxīn) — trung tâm R&D", "打样员 (dǎyàngyuán) — nhân viên làm mẫu thử", "新产品开发 (xīn chǎnpǐn kāifā) — phát triển sản phẩm mới"],
        "example": "研发部负责根据客户样品进行图纸设计。(Yánfā bù fùzé gēnjù kèhù yàngpǐn jìnxíng túzhǐ shèjì.) — Phòng R&D phụ trách thiết kế bản vẽ dựa theo mẫu của khách hàng."
    },
    {
        "id": 20, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "安全帽", "pinyin": "ānquánmào", "meaning": "mũ bảo hộ lao động",
        "collocations": ["佩戴安全帽 (pèidài ānquánmào) — đội mũ bảo hộ", "劳保用品 (láobǎo yòngpǐn) — đồ bảo hộ lao động", "安全规范 (ānquán guīfàn) — quy chuẩn an toàn"],
        "example": "不戴安全帽，严禁进入生产车间！(Bù dài ānquánmào, yánjìn jìnrù shēngchǎn chējiān!) — Không đội mũ bảo hộ, nghiêm cấm bước vào xưởng sản xuất!"
    },
    {
        "id": 21, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "收到", "pinyin": "shōudào", "meaning": "đã nhận được (chỉ thị, thông báo)",
        "collocations": ["收到指示 (shōudào zhǐshì) — đã nhận được chỉ thị", "收到通知 (shōudào tōngzhī) — đã nhận thông báo", "收到回复 (shōudào huífù) — đã nhận phản hồi"],
        "example": "收到，我马上安排车间组长挑选不良品。(Shōudào, wǒ mǎshàng ānpái chējiān zǔzhǎng tiāoxuǎn bùliángpǐn.) — Đã nhận, tôi bố trí tổ trưởng lựa hàng lỗi ra ngay."
    },
    {
        "id": 22, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "马上", "pinyin": "mǎshàng", "meaning": "ngay lập tức",
        "collocations": ["马上处理 (mǎshàng chǔlǐ) — xử lý ngay lập tức", "马上跟进 (mǎshàng gēnjìn) — bám sát tiến độ ngay", "马上核实 (mǎshàng héshí) — xác minh lại ngay"],
        "example": "收到通知，我马上通知产线组织加班。(Shōudào tōngzhī, wǒ mǎshàng tōngzhī chǎnxiàn zǔzhī jiābān.) — Nhận thông báo, tôi lập tức báo chuyền tăng ca ngay."
    },
    {
        "id": 23, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "核对", "pinyin": "héduì", "meaning": "đối chiếu, so sánh kiểm tra lại",
        "collocations": ["核对物料 (héduì wùliào) — đối chiếu vật tư", "核对数量 (héduì shùliàng) — đối chiếu số lượng", "麻烦核对 (máfan héduì) — phiền đối chiếu giúp"],
        "example": "麻烦仓库帮忙核对这批面料的实际库存。(Máfan cāngkù bāngmáng héduì zhè pī miànliào de shíjì kùcún.) — Phiền kho hỗ trợ đối chiếu lượng tồn kho thực tế của lô vải này."
    },
    {
        "id": 24, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "发", "pinyin": "fā", "meaning": "gửi (tin nhắn, mail), phát (vật liệu)",
        "collocations": ["发群里 (fā qún lǐ) — gửi vào trong nhóm", "发料单 (fāliàodān) — phiếu cấp phát vật tư", "发邮件 (fā yóujiàn) — gửi email"],
        "example": "生产日报表已经发群里，请主管查阅。(Shēngchǎn rì bàobiǎo yǐjīng fā qún lǐ, qǐng zhǔguǎn cháyuè.) — Báo cáo ngày đã gửi vào nhóm, mời chủ quản duyệt."
    },
    {
        "id": 25, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "确认", "pinyin": "quèrèn", "meaning": "xác nhận",
        "collocations": ["请确认 (qǐng quèrèn) — xin vui lòng xác nhận", "签字确认 (qiānzì quèrèn) — ký tên xác nhận", "首件确认 (shǒujiàn quèrèn) — duyệt mẫu đầu chuyền"],
        "example": "排产计划已发群里，请各位主管确认。(Páichǎn jìhuà yǐ fā qún lǐ, qǐng gèwèi zhǔguǎn quèrèn.) — Lịch sản xuất đã gửi nhóm, xin các chủ quản xác nhận giúp."
    },
    {
        "id": 26, "lesson": "Buổi 1: Sơ đồ & Bộ phận",
        "word": "异常", "pinyin": "yìcháng", "meaning": "bất thường, sự cố phát sinh",
        "collocations": ["现场异常 (xiànchǎng yìcháng) — sự cố tại hiện trường", "品质异常 (pǐnzhì yìcháng) — bất thường chất lượng", "异常反馈 (yìcháng fǎnkuì) — báo cáo sự cố"],
        "example": "产线一有异常，必须立刻向上级汇报。(Chǎnxiàn yī yǒu yìcháng, bìxū lìkè xiàng shàngjí huìbào.) — Chuyền có sự cố là phải lập tức báo cáo cấp trên ngay."
    },

    # ==================== BUỔI 2: WECHAT CÔNG XƯỞNG & NỘI QUY CHẤM CÔNG (18 TỪ) ====================
    {
        "id": 27, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "工作群", "pinyin": "gōngzuò qún", "meaning": "nhóm làm việc (WeChat/Zalo tác nghiệp)",
        "collocations": ["生产工作群 (shēngchǎn gōngzuò qún) — nhóm làm việc sản xuất", "加入工作群 (jiārù gōngzuò qún) — vào nhóm làm việc", "工作群通知 (gōngzuò qún tōngzhī) — thông báo trong nhóm"],
        "example": "所有生产指令和加班通知都会第一时间发在工作群里。(Suǒyǒu shēngchǎn zhǐlìng hé jiābān tōngzhī dōu huì dì-yī shíjiān fā zài gōngzuò qún lǐ.) — Mọi chỉ thị sản xuất và thông báo tăng ca đều sẽ gửi vào nhóm làm việc trước tiên."
    },
    {
        "id": 28, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "马上处理", "pinyin": "mǎshàng chǔlǐ", "meaning": "xử lý ngay lập tức (không trì hoãn)",
        "collocations": ["马上跟进 (mǎshàng gēnjìn) — bám sát ngay", "马上核实 (mǎshàng héshí) — xác minh lại ngay", "立即安排 (lìjí ānpái) — bố trí làm ngay"],
        "example": "2号线模具卡住了，收到，我马上处理！(Èr hào xiàn mújù kǎzhù le, shōudào, wǒ mǎshàng chǔlǐ!) — Khuôn chuyền 2 bị kẹt rồi, đã nhận tin, em đi xử lý ngay!"
    },
    {
        "id": 29, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "发群里", "pinyin": "fā qún lǐ", "meaning": "gửi vào trong nhóm làm việc",
        "collocations": ["已发群里 (yǐ fā qún lǐ) — đã gửi vào nhóm rồi", "照片已发群里 (zhàopiàn yǐ fā qún lǐ) — ảnh đã gửi nhóm", "文件已发群里 (wénjiàn yǐ fā qún lǐ) — tệp đã gửi nhóm"],
        "example": "今天的生产日报表已发群里，请主管查阅。(Jīntiān de shēngchǎn rì bàobiǎo yǐ fā qún lǐ, qǐng zhǔguǎn cháyuè.) — Báo cáo sản xuất ngày hôm nay đã gửi nhóm, mời chủ quản duyệt."
    },
    {
        "id": 30, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "麻烦核对", "pinyin": "máfan héduì", "meaning": "phiền đối chiếu giúp (số liệu, tồn kho)",
        "collocations": ["核对库存 (héduì kùcún) — đối chiếu tồn kho", "核对数量 (héduì shùliàng) — đối chiếu số lượng", "核对账目 (héduì zhàngmù) — đối chiếu sổ sách"],
        "example": "本周考勤表已发群里，麻烦各位组长核对一下。(Běn zhōu kǎoqín biǎo yǐ fā qún lǐ, máfan gèwèi zǔzhǎng héduì yíxià.) — Bảng chấm công tuần này đã gửi nhóm, phiền các tổ trưởng đối chiếu lại giúp."
    },
    {
        "id": 31, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "请指示", "pinyin": "qǐng zhǐshì", "meaning": "xin cấp trên cho chỉ thị (sự cố vượt quyền)",
        "collocations": ["请领导指示 (qǐng lǐngdǎo zhǐshì) — xin lãnh đạo chỉ đạo", "等候指示 (děnghòu zhǐshì) — chờ chỉ thị", "请主管批示 (qǐng zhǔguǎn pīshì) — xin chủ quản phê duyệt"],
        "example": "目前1号线停线待料，预计延误两小时，请指示！(Mùqián yī hào xiàn tíngxiàn dàiliào, yùjì yánwù liǎng xiǎoshí, qǐng zhǐshì!) — Hiện tại chuyền 1 dừng chuyền chờ liệu, dự kiến chậm 2 tiếng, xin sếp cho chỉ thị!"
    },
    {
        "id": 32, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "厂规", "pinyin": "chǎngguī", "meaning": "nội quy nhà xưởng, quy chế công ty",
        "collocations": ["遵守厂规 (zūnshǒu chǎngguī) — tuân thủ nội quy xưởng", "违反厂规 (wéifǎn chǎngguī) — vi phạm nội quy xưởng", "厂规厂纪 (chǎngguī chǎngjì) — kỷ luật nội quy xưởng"],
        "example": "进入工厂生产车间，所有人必须严格遵守厂规。(Jìnrù gōngchǎng shēngchǎn chējiān, suǒyǒu rén bìxū yángé zūnshǒu chǎngguī.) — Bước vào xưởng sản xuất nhà máy, tất cả mọi người bắt buộc phải tuân thủ nghiêm nội quy."
    },
    {
        "id": 33, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "考勤", "pinyin": "kǎoqín", "meaning": "chấm công, theo dõi ngày công thực tế",
        "collocations": ["考勤表 (kǎoqín biǎo) — bảng chấm công", "考勤机 (kǎoqín jī) — máy chấm công", "考勤制度 (kǎoqín zhìdù) — chế độ chấm công"],
        "example": "人事部每月月底会统计全厂员工的考勤记录。(Rénshì bù měi yuè yuèdǐ huì tǒngjì quán chǎng yuángōng de kǎoqín jìlù.) — Phòng nhân sự cuối mỗi tháng sẽ thống kê bảng chấm công của toàn xưởng."
    },
    {
        "id": 34, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "打卡", "pinyin": "dǎkǎ", "meaning": "quẹt thẻ chấm công (vân tay, khuôn mặt)",
        "collocations": ["上班打卡 (shàngbān dǎkǎ) — quẹt thẻ vào ca", "下班打卡 (xiàbān dǎkǎ) — quẹt thẻ tan ca", "漏打卡 (lòu dǎkǎ) — quên/sót quẹt thẻ"],
        "example": "每天上下班必须准时打卡，不能遗漏。(Měitiān shàngxiàbān bìxū zhǔnshí dǎkǎ, bùnéng yílòu.) — Mỗi ngày lên xuống ca bắt buộc phải quẹt thẻ đúng giờ, không được bỏ sót."
    },
    {
        "id": 35, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "代替打卡", "pinyin": "dàitì dǎkǎ", "meaning": "quẹt thẻ hộ (gian lận chấm công)",
        "collocations": ["严禁代替打卡 (yánjìn dàitì dǎkǎ) — nghiêm cấm quẹt thẻ hộ", "代打卡行为 (dài dǎkǎ xíngwéi) — hành vi quẹt thẻ hộ", "违规打卡 (wéiguī dǎkǎ) — quẹt thẻ vi phạm quy định"],
        "example": "车间严禁代替打卡，如有发现一律按旷工处理并严肃罚款。(Chējiān yánjìn dàitì dǎkǎ, rú yǒu fāxiàn yílǜ àn kuànggōng chǔlǐ bìng yánsù fákuǎn.) — Phân xưởng nghiêm cấm quẹt thẻ hộ, nếu phát hiện đều xử lý nghỉ không phép và phạt tiền nghiêm khắc."
    },
    {
        "id": 36, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "准时", "pinyin": "zhǔnshí", "meaning": "đúng giờ (vào ca, họp giao ban)",
        "collocations": ["准时上班 (zhǔnshí shàngbān) — đi làm đúng giờ", "准时交货 (zhǔnshí jiāohuò) — giao hàng đúng hẹn", "准时开会 (zhǔnshí kāihuì) — họp đúng giờ"],
        "example": "早会八点准时开始，请大家提前五分钟到场。(Zǎohuì bā diǎn zhǔnshí kāishǐ, qǐng dàjiā tíqián wǔ fēnzhōng dào chǎng.) — Họp giao ban sáng đúng 8 giờ bắt đầu, mời mọi người có mặt trước 5 phút."
    },
    {
        "id": 37, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "迟到", "pinyin": "chídào", "meaning": "đi muộn, trễ giờ làm việc",
        "collocations": ["迟到早退 (chídào zǎotuì) — đi muộn về sớm", "迟到扣钱 (chídào kòu qián) — đi muộn trừ tiền", "迟到记录 (chídào jìlù) — biên bản đi muộn"],
        "example": "本月迟到三次以上者，取消当月全勤奖。(Běn yuè chídào sān cì yǐshàng zhě, qǔxiāo dāng yuè quánqín jiǎng.) — Người đi muộn từ 3 lần trở lên trong tháng này sẽ bị hủy tiền thưởng chuyên cần."
    },
    {
        "id": 38, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "请假单", "pinyin": "qǐngjià dān", "meaning": "đơn xin nghỉ phép",
        "collocations": ["填请假单 (tián qǐngjià dān) — điền đơn xin nghỉ", "审批请假单 (shēnpī qǐngjià dān) — duyệt đơn xin nghỉ", "请假手续 (qǐngjià shǒuxù) — thủ tục xin nghỉ phép"],
        "example": "员工请假必须提前填写请假单并找主管签字确认。(Yuángōng qǐngjià bìxū tíqián tiánxiě qǐngjià dān bìng zhǎo zhǔguǎn qiānzì quèrèn.) — Nhân viên xin nghỉ phải điền đơn từ trước và tìm chủ quản ký xác nhận."
    },
    {
        "id": 39, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "事假", "pinyin": "shìjià", "meaning": "nghỉ việc riêng (không hưởng lương)",
        "collocations": ["请事假 (qǐng shìjià) — xin nghỉ việc riêng", "事假扣薪 (shìjià kòu xīn) — nghỉ việc riêng trừ lương", "紧急事假 (jǐnjí shìjià) — nghỉ việc riêng khẩn cấp"],
        "example": "因为家里有急事，我想向主管请两天事假。(Yīnwèi jiālǐ yǒu jíshì, wǒ xiǎng xiàng zhǔguǎn qǐng liǎng tiān shìjià.) — Vì gia đình có việc gấp, em muốn xin chủ quản nghỉ việc riêng 2 ngày."
    },
    {
        "id": 40, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "病假", "pinyin": "bìngjià", "meaning": "nghỉ ốm (có giấy chứng nhận y tế)",
        "collocations": ["请病假 (qǐng bìngjià) — xin nghỉ ốm", "病假单 (bìngjià dān) — đơn xin nghỉ ốm", "医院证明 (yīyuàn zhèngmíng) — giấy chứng nhận bệnh viện"],
        "example": "今天我发高烧身体不适，去医院看病想请一天病假。(Jīntiān wǒ fā gāoshāo shēntǐ bùshì, qù yīyuàn kànbìng xiǎng qǐng yì tiān bìngjià.) — Hôm nay em sốt cao không khỏe, đi viện khám nên muốn xin nghỉ ốm 1 ngày."
    },
    {
        "id": 41, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "旷工", "pinyin": "kuànggōng", "meaning": "tự ý bỏ việc, nghỉ không phép",
        "collocations": ["无故旷工 (wúgù kuànggōng) — tự ý bỏ việc không lý do", "按旷工处理 (àn kuànggōng chǔlǐ) — xử lý theo diện bỏ việc", "连续旷工 (liánxù kuànggōng) — bỏ việc liên tiếp"],
        "example": "没经过主管批准就不来上班的，公司一律按旷工处理！(Méi jīngguò zhǔguǎn pīzhǔn jiù bù lái shàngbān de, gōngsī yílǜ àn kuànggōng chǔlǐ!) — Chưa được chủ quản duyệt mà tự ý không đi làm, công ty đều xử lý theo diện bỏ việc!"
    },
    {
        "id": 42, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "罚款", "pinyin": "fákuǎn", "meaning": "phạt tiền (chế tài kinh tế do vi phạm)",
        "collocations": ["违规罚款 (wéiguī fákuǎn) — phạt tiền do vi phạm", "罚款单 (fákuǎn dān) — biên bản phạt tiền", "通报罚款 (tōngbào fákuǎn) — thông báo phạt tiền"],
        "example": "上班时间在车间吸烟或者睡觉，发现一次严肃罚款。(Shàngbān shíjiān zài chējiān xīyān huòzhě shuìjiào, fāxiàn yí cì yánsù fákuǎn.) — Trong giờ làm việc hút thuốc hoặc ngủ trong xưởng, phát hiện một lần phạt tiền nghiêm khắc."
    },
    {
        "id": 43, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "情况说明", "pinyin": "qíngkuàng shuōmíng", "meaning": "bản giải trình sự việc (khi máy hỏng, quên quẹt)",
        "collocations": ["写情况说明 (xiě qíngkuàng shuōmíng) — viết bản giải trình sự việc", "情况说明书 (qíngkuàng shuōmíngshū) — văn bản giải trình", "签字补卡 (qiānzì bǔ kǎ) — ký tên quẹt bù công"],
        "example": "要是考勤机故障导致漏打卡，可以写一份情况说明找主管签字。(Yàoshi kǎoqín jī gùzhàng dǎozhì lòu dǎkǎ, kěyǐ xiě yí fèn qíngkuàng shuōmíng zhǎo zhǔguǎn qiānzì.) — Nếu máy chấm công hỏng dẫn đến quên quẹt thẻ, có thể viết bản giải trình tìm sếp ký."
    },
    {
        "id": 44, "lesson": "Buổi 2: WeChat & Chấm công",
        "word": "全勤奖", "pinyin": "quánqín jiǎng", "meaning": "tiền thưởng chuyên cần cả tháng",
        "collocations": ["当月全勤奖 (dāngyuè quánqín jiǎng) — thưởng chuyên cần tháng này", "拿全勤奖 (ná quánqín jiǎng) — nhận thưởng chuyên cần", "扣除全勤奖 (kòuchú quánqín jiǎng) — trừ tiền thưởng chuyên cần"],
        "example": "只要本月不迟到不旷工，就能领到全勤奖。(Zhǐyào běn yuè bù chídào bù kuànggōng, jiù néng lǐng dào quánqín jiǎng.) — Chỉ cần tháng này không đi muộn không bỏ việc thì sẽ nhận được tiền thưởng chuyên cần."
    },
    # ==================== BUỔI 3: 5S, AN TOÀN & HỌP ĐẦU CA (20 TỪ) ====================
    {
        "id": 45, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "整理", "pinyin": "zhěnglǐ", "meaning": "sàng lọc, thu dọn gọn lại (S1)",
        "collocations": ["整理现场 (zhěnglǐ xiànchǎng) — sàng lọc thu dọn hiện trường", "整理文件 (zhěnglǐ wénjiàn) — sắp xếp lại tài liệu", "安排人员整理 (ānpái rényuán zhěnglǐ) — bố trí người thu dọn"],
        "example": "放设备的地方安排人员整理一下，设备摆放得很乱。(Fàng shèbèi de dìfang ānpái rényuán zhěnglǐ yíxià, shèbèi bǎifàng de hěn luàn.) — Chỗ đặt thiết bị bố trí nhân viên thu dọn một chút, thiết bị bày đặt rất lộn xộn."
    },
    {
        "id": 46, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "整顿", "pinyin": "zhěngdùn", "meaning": "sắp xếp, chấn chỉnh ngăn nắp (S2)",
        "collocations": ["整顿车间 (zhěngdùn chējiān) — chấn chỉnh sắp xếp phân xưởng", "定位整顿 (dìngwèi zhěngdùn) — sắp xếp đúng vị trí quy định", "整齐排列 (zhěngqí páiliè) — xếp hàng ngay ngắn"],
        "example": "整理完多余物品后，要按区域进行整顿和定位。(Zhěnglǐ wán duōyú wùpǐn hòu, yào àn qūyù jìnxíng zhěngdùn hé dìngwèi.) — Sau khi sàng lọc xong đồ thừa, phải tiến hành sắp xếp và định vị theo khu vực."
    },
    {
        "id": 47, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "清扫", "pinyin": "qīngsǎo", "meaning": "quét dọn, làm sạch (S3)",
        "collocations": ["清扫工位 (qīngsǎo gōngwèi) — quét dọn vị trí làm việc", "清扫地面 (qīngsǎo dìmiàn) — quét sạch mặt sàn", "擦干净 (cā gānjìng) — lau chùi sạch sẽ"],
        "example": "每天下班前，作业员必须清扫自己的工位并把机器擦干净。(Měitiān xiàbān qián, zuòyèyuán bìxū qīngsǎo zìjǐ de gōngwèi bìng bǎ jīqì cā gānjìng.) — Mỗi ngày trước khi tan ca, công nhân phải quét dọn chỗ làm và lau sạch máy móc."
    },
    {
        "id": 48, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "清洁", "pinyin": "qīngjié", "meaning": "sạch sẽ, duy trì vệ sinh đạt chuẩn (S4)",
        "collocations": ["保持清洁 (bǎochí qīngjié) — giữ gìn sạch sẽ", "清洁标准 (qīngjié biāozhǔn) — tiêu chuẩn vệ sinh", "清洁度 (qīngjiédù) — độ sạch sẽ"],
        "example": "无尘车间对环境清洁度的要求非常严格。(Wúchén chējiān duì huánjìng qīngjiédù de yāoqiú fēicháng yángé.) — Phòng sạch có yêu cầu rất nghiêm ngặt về độ sạch sẽ của môi trường."
    },
    {
        "id": 49, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "素养", "pinyin": "sùyǎng", "meaning": "ý thức kỷ luật, tác phong làm việc (S5)",
        "collocations": ["员工素养 (yuángōng sùyǎng) — tác phong/ý thức nhân viên", "职业素养 (zhíyè sùyǎng) — tác phong nghề nghiệp", "提高素养 (tígāo sùyǎng) — nâng cao ý thức kỷ luật"],
        "example": "自觉遵守厂规、不迟到不聊天，就是良好的员工素养。(Zìjué zūnshǒu chǎngguī, bù chídào bù liáotiān, jiùshì liánghǎo de yuángōng sùyǎng.) — Tự giác tuân thủ nội quy, không đi muộn không nói chuyện, chính là ý thức tác phong tốt."
    },
    {
        "id": 50, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "放回原处", "pinyin": "fàng huí yuánchù", "meaning": "đặt lại chỗ cũ",
        "collocations": ["工具放回原处 (gōngjù fàng huí yuánchù) — đặt dụng cụ lại chỗ cũ", "用完放回原处 (yòngwán fàng huí yuánchù) — dùng xong để lại chỗ cũ", "归位放置 (guīwèi fàngzhì) — xếp về đúng vị trí"],
        "example": "使用完后，所有工具必须放回原处！(Shǐyòng wán hòu, suǒyǒu gōngjù bìxū fàng huí yuánchù!) — Sau khi dùng xong, tất cả công cụ bắt buộc phải đặt lại chỗ cũ!"
    },
    {
        "id": 51, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "收拾整齐", "pinyin": "shōushi zhěngqí", "meaning": "thu dọn gọn gàng, ngăn nắp",
        "collocations": ["把东西收拾整齐 (bǎ dōngxi shōushi zhěngqí) — dọn đồ đạc gọn gàng", "桌面收拾整齐 (zhuōmiàn shōushi zhěngqí) — dọn mặt bàn gọn gàng", "下班前收拾 (xiàbān qián shōushi) — thu dọn trước khi tan ca"],
        "example": "今天下午下班前要跟下属宣导好，出门前就把东西收拾整齐。(Jīntiān xiàwǔ xiàbān qián yào gēn xiàshǔ xuāndǎo hǎo, chūmén qián jiù bǎ dōngxi shōushi zhěngqí.) — Chiều nay trước khi tan ca phải phổ biến kỹ cho cấp dưới, trước khi ra về phải thu dọn đồ đạc gọn gàng."
    },
    {
        "id": 52, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "劳保用品", "pinyin": "láobǎo yòngpǐn", "meaning": "đồ bảo hộ lao động",
        "collocations": ["穿戴劳保用品 (chuāndài láobǎo yòngpǐn) — mặc/đeo đồ bảo hộ", "领取劳保用品 (lǐngqǔ láobǎo yòngpǐn) — lĩnh đồ bảo hộ", "劳保鞋 (láobǎoxié) — giày bảo hộ"],
        "example": "进入车间之前，所有员工都必须戴好劳保用品。(Jìnrù chējiān zhīqián, suǒyǒu yuángōng dōu bìxū dài hǎo láobǎo yòngpǐn.) — Trước khi vào xưởng, tất cả nhân viên đều phải mang đầy đủ đồ bảo hộ lao động."
    },
    {
        "id": 53, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "静电手环", "pinyin": "jìngdiàn shǒuhuán", "meaning": "vòng đeo tay chống tĩnh điện",
        "collocations": ["戴静电手环 (dài jìngdiàn shǒuhuán) — đeo vòng chống tĩnh điện", "防静电 (fáng jìngdiàn) — chống tĩnh điện", "手环接地 (shǒuhuán jiēdì) — vòng tay nối đất"],
        "example": "工人在工作中要戴静电手环，特别在工作时不能说话。(Gōngrén zài gōngzuò zhōng yào dài jìngdiàn shǒuhuán, tèbié zài gōngzuò shí bùnéng shuōhuà.) — Công nhân trong lúc làm việc phải đeo vòng chống tĩnh điện, đặc biệt lúc làm không được nói chuyện."
    },
    {
        "id": 54, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "静电手套", "pinyin": "jìngdiàn shǒutào", "meaning": "găng tay chống tĩnh điện",
        "collocations": ["戴静电手套 (dài jìngdiàn shǒutào) — đeo găng tay tĩnh điện", "静电手指套 (jìngdiàn shǒuzhǐtào) — bao ngón chống tĩnh điện", "更换手套 (gēnghuàn shǒutào) — thay găng tay"],
        "example": "接触电子元件时，必须戴好静电手环和静电手套。(Jiēchù diànzǐ yuánjiàn shí, bìxū dài hǎo jìngdiàn shǒuhuán hé jìngdiàn shǒutào.) — Khi tiếp xúc linh kiện điện tử, bắt buộc phải đeo vòng và găng tay chống tĩnh điện."
    },
    {
        "id": 55, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "消防", "pinyin": "xiāofáng", "meaning": "phòng cháy chữa cháy (PCCC)",
        "collocations": ["消防通道 (xiāofáng tōngdào) — lối đi thoát hiểm PCCC", "消防器材 (xiāofáng qìcái) — thiết bị PCCC", "灭火器 (mièhuǒqì) — bình chữa cháy"],
        "example": "消防通道严禁堆放货物，必须随时保持畅通。(Xiāofáng tōngdào yánjìn duīfàng huòwù, bìxū suíshí bǎochí chàngtōng.) — Lối đi PCCC nghiêm cấm chất đống hàng hóa, phải luôn giữ thông thoáng."
    },
    {
        "id": 56, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "禁止吸烟", "pinyin": "jìnzhǐ xīyān", "meaning": "cấm hút thuốc",
        "collocations": ["车间禁止吸烟 (chējiān jìnzhǐ xīyān) — xưởng cấm hút thuốc", "严禁吸烟 (yánjìn xīyān) — nghiêm cấm hút thuốc", "吸烟区 (xīyānqū) — khu vực hút thuốc"],
        "example": "车间里禁止吸烟，违者一律严肃罚款！(Chējiān lǐ jìnzhǐ xīyān, wéizhě yílǜ yánsù fákuǎn!) — Trong phân xưởng cấm hút thuốc, người vi phạm đều bị phạt tiền nghiêm khắc!"
    },
    {
        "id": 57, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "早会", "pinyin": "zǎohuì", "meaning": "họp giao ban đầu ca sáng",
        "collocations": ["开早会 (kāi zǎohuì) — họp đầu ca sáng", "准时参加早会 (zhǔnshí cānjiā zǎohuì) — dự họp sáng đúng giờ", "早会总结 (zǎohuì zǒngjié) — tổng kết trong buổi họp sáng"],
        "example": "早会是定的每天八点开会，需要准时参与。(Zǎohuì shì dìng de měitiān bā diǎn kāihuì, xūyào zhǔnshí cānyù.) — Họp sáng cố định 8 giờ mỗi ngày, cần tham gia đúng giờ."
    },
    {
        "id": 58, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "例会", "pinyin": "lìhuì", "meaning": "họp định kỳ (họp tuần, họp tháng)",
        "collocations": ["开例会 (kāi lìhuì) — họp định kỳ", "每周例会 (měi zhōu lìhuì) — họp định kỳ hàng tuần", "会议室开会 (huìyìshì kāihuì) — họp tại phòng họp"],
        "example": "今天下午两点在会议室开部门例会，请大家准时到场。(Jīntiān xiàwǔ liǎng diǎn zài huìyìshì kāi bùmén lìhuì, qǐng dàjiā zhǔnshí dàochǎng.) — Chiều nay 2 giờ họp định kỳ bộ phận tại phòng họp, mời mọi người có mặt đúng giờ."
    },
    {
        "id": 59, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "汇报", "pinyin": "huìbào", "meaning": "báo cáo lên cấp trên",
        "collocations": ["向上级汇报 (xiàng shàngjí huìbào) — báo cáo cấp trên", "汇报工作 (huìbào gōngzuò) — báo cáo công việc", "汇报进度 (huìbào jìndù) — báo cáo tiến độ"],
        "example": "如果有任何生产异常，必须立刻向主管汇报。(Rúguǒ yǒu rènhé shēngchǎn yìcháng, bìxū lìkè xiàng zhǔguǎn huìbào.) — Nếu có bất kỳ bất thường sản xuất nào, phải lập tức báo cáo cho chủ quản."
    },
    {
        "id": 60, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "检讨", "pinyin": "jiǎntǎo", "meaning": "kiểm điểm, rà soát tìm nguyên nhân lỗi",
        "collocations": ["检讨各线 (jiǎntǎo gè xiàn) — rà soát kiểm điểm các chuyền", "检讨改善 (jiǎntǎo gǎishàn) — kiểm điểm và cải thiện", "主动检讨 (zhǔdòng jiǎntǎo) — chủ động rà soát"],
        "example": "老板说我们有很多问题，所以今天要检讨一下各部门的进度。(Lǎobǎn shuō wǒmen yǒu hěn duō wèntí, suǒyǐ jīntiān yào jiǎntǎo yíxià gè bùmén de jìndù.) — Sếp nói chúng ta có nhiều vấn đề, nên hôm nay phải rà soát kiểm điểm tiến độ các bộ phận."
    },
    {
        "id": 61, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "签核", "pinyin": "qiānhé", "meaning": "ký duyệt, phê chuẩn hồ sơ",
        "collocations": ["主管签核 (zhǔguǎn qiānhé) — chủ quản ký duyệt", "帮我签核 (bāng wǒ qiānhé) — ký duyệt giúp tôi", "签核文件 (qiānhé wénjiàn) — ký duyệt văn bản"],
        "example": "下周老板去出差，需要签核的文件请您今天帮我签核。(Xià zhōu lǎobǎn qù chūchāi, xūyào qiānhé de wénjiàn qǐng nín jīntiān bāng wǒ qiānhé.) — Tuần sau sếp đi công tác, tài liệu cần duyệt mời ngài hôm nay ký duyệt giúp em."
    },
    {
        "id": 62, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "整改", "pinyin": "zhěnggǎi", "meaning": "chấn chỉnh, khắc phục điểm sai",
        "collocations": ["立即整改 (lìjí zhěnggǎi) — khắc phục ngay lập tức", "整改状况 (zhěnggǎi zhuàngkuàng) — tình trạng khắc phục", "回复整改 (huífù zhěnggǎi) — báo cáo kết quả khắc phục"],
        "example": "针对群里发的4个5S问题点，麻烦在工作群里回复整改状况。(Zhēnduì qún lǐ fā de sì gè 5S wèntí diǎn, máfan zài gōngzuò qún lǐ huífù zhěnggǎi zhuàngkuàng.) — Đối với 4 điểm vấn đề 5S gửi trong nhóm, phiền trả lời tình trạng khắc phục trong nhóm làm việc."
    },
    {
        "id": 63, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "落实", "pinyin": "luòshí", "meaning": "thực hiện đến nơi đến chốn",
        "collocations": ["落实整改 (luòshí zhěnggǎi) — thực hiện khắc phục triệt để", "落实标准 (luòshí biāozhǔn) — thực hiện đúng tiêu chuẩn", "落实到位 (luòshí dàowèi) — triển khai triệt để"],
        "example": "安全无小事，大家要落实整改并严格执行6S标准。(Ānquán wú xiǎoshì, dàjiā yào luòshí zhěnggǎi bìng yángé zhíxíng 6S biāozhǔn.) — An toàn không có chuyện nhỏ, mọi người phải thực hiện khắc phục triệt để và chấp hành nghiêm tiêu chuẩn 6S."
    },
    {
        "id": 64, "lesson": "Buổi 3: 5S, An toàn & Họp đầu ca",
        "word": "注意安全", "pinyin": "zhùyì ānquán", "meaning": "chú ý an toàn",
        "collocations": ["特别注意安全 (tèbié zhùyì ānquán) — đặc biệt chú ý an toàn", "安全生产 (ānquán shēngchǎn) — sản xuất an toàn", "关闭电源 (guānbì diànyuán) — tắt nguồn điện"],
        "example": "下班前你要关闭空调、电扇、电灯，大家一定要注意安全！(Xiàbān qián nǐ yào guānbì kōngtiáo, diànshàn, diàndēng, dàjiā yídìng yào zhùyì ānquán!) — Trước khi tan ca phải tắt điều hòa, quạt điện, đèn điện, mọi người nhất định phải chú ý an toàn!"
    }
]

HISTORY_FILE = "study_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_history(entry):
    hist = load_history()
    hist.insert(0, entry)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(hist, f, ensure_ascii=False, indent=2)

# --- QUẢN LÝ SESSION STATE ---
if "learned_ids" not in st.session_state:
    st.session_state.learned_ids = set()
if "failed_ids" not in st.session_state:
    st.session_state.failed_ids = set()
if "card_idx" not in st.session_state:
    st.session_state.card_idx = 0
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "current_scope" not in st.session_state:
    st.session_state.current_scope = "Tất cả từ vựng (64 từ)"

# STATE CHO TRẮC NGHIỆM TỪNG CÂU
if "quiz_active_idx" not in st.session_state:
    st.session_state.quiz_active_idx = 0
if "quiz_list" not in st.session_state:
    st.session_state.quiz_list = []
if "quiz_answered_correctly" not in st.session_state:
    st.session_state.quiz_answered_correctly = False
if "quiz_error_msg" not in st.session_state:
    st.session_state.quiz_error_msg = ""
if "quiz_wrong_attempts" not in st.session_state:
    st.session_state.quiz_wrong_attempts = 0

# --- TIÊU ĐỀ TRANG TRÍ VỚI NÉT NỮ TÍNH DỄ THƯƠNG ---
st.markdown("""
<div class="hero-title-box">
    <div class="hero-badge">🌸 TIẾNG TRUNG CÔNG XƯỞNG THỰC CHIẾN ✨</div>
    <h1 class="hero-title">TIẾNG TRUNG CÔNG XƯỞNG</h1>
    <p class="hero-subtitle">Góc học từ vựng & luyện phản xạ nhà xưởng nhẹ nhàng, thanh lịch 🌷</p>
</div>
""", unsafe_allow_html=True)

# Ô NHẬP TÊN HỌC VIÊN
s_name = st.text_input("🌷 Họ tên học viên:", value=st.session_state.student_name, placeholder="Ví dụ: Diệu Linh, Minh Anh...")
if s_name:
    st.session_state.student_name = s_name.strip()

# --- 1. PHẠM VI BÀI HỌC (LỌC THEO BÀI) ---
st.markdown("**Phạm vi từ vựng bài học:**")
scope_options = [
    "Tất cả từ vựng (64 từ)",
    "Buổi 1: Sơ đồ & Bộ phận (26 từ)",
    "Buổi 2: WeChat & Chấm công (18 từ)",
    "Buổi 3: 5S, An toàn & Họp đầu ca (20 từ)"
]

selected_scope = st.radio(
    "scope_radio",
    scope_options,
    index=0,
    horizontal=True,
    label_visibility="collapsed"
)

# Xử lý khi đổi phạm vi bài học
if selected_scope != st.session_state.current_scope:
    st.session_state.current_scope = selected_scope
    st.session_state.card_idx = 0
    st.session_state.quiz_list = []
    if "match_items" in st.session_state:
        del st.session_state["match_items"]
    st.rerun()

if selected_scope == "Buổi 1: Sơ đồ & Bộ phận (26 từ)":
    current_vocab = [w for w in VOCAB_DATA if w["lesson"] == "Buổi 1: Sơ đồ & Bộ phận"]
elif selected_scope == "Buổi 2: WeChat & Chấm công (18 từ)":
    current_vocab = [w for w in VOCAB_DATA if w["lesson"] == "Buổi 2: WeChat & Chấm công"]
elif selected_scope == "Buổi 3: 5S, An toàn & Họp đầu ca (20 từ)":
    current_vocab = [w for w in VOCAB_DATA if w["lesson"] == "Buổi 3: 5S, An toàn & Họp đầu ca"]
else:
    current_vocab = VOCAB_DATA

# --- 2. DÀN HÀNG NGANG: CHẾ ĐỘ LUYỆN TẬP ---
st.markdown("**Chế độ luyện tập:**")
mode_choice = st.radio(
    "mode_radio",
    ["Thẻ từ", "Trắc nghiệm", "Nối từ", "Mục lục từ", "Lịch sử"],
    index=0,
    horizontal=True,
    label_visibility="collapsed"
)

# --- THỐNG KÊ TIẾN ĐỘ ---
total_words = len(current_vocab)
scope_ids = {w["id"] for w in current_vocab}
learned_count = len(st.session_state.learned_ids.intersection(scope_ids))
failed_count = len(st.session_state.failed_ids.intersection(scope_ids))
pct = int((learned_count / total_words) * 100) if total_words > 0 else 0

st.markdown(f"🌸 **Tiến độ bài học:** 📚 Tổng: **{total_words}** từ | ✓ Đã thuộc: **{learned_count}/{total_words}** | ⚡ Cần ôn: **{failed_count}/{total_words}** | 🎯 Thuộc: **{pct}%**")
st.progress(pct / 100)
st.markdown("---")

# ==================== CHẾ ĐỘ 1: THẺ TỪ (LẬT 3D + LẬT NGẪU NHIÊN) ====================
if mode_choice == "Thẻ từ":
    if total_words == 0:
        st.warning("Không có từ nào trong danh mục.")
    else:
        if st.session_state.card_idx >= total_words:
            st.session_state.card_idx = 0

        top_btn1, top_btn2 = st.columns(2)
        with top_btn1:
            st.caption(f"Thẻ hiện tại: **{st.session_state.card_idx + 1} / {total_words}** 🎀")
        with top_btn2:
            if st.button("🎲 Xáo thẻ ngẫu nhiên", use_container_width=True):
                st.session_state.card_idx = random.randint(0, total_words - 1)
                st.rerun()

        cur_word = current_vocab[st.session_state.card_idx]
        colloc_html = "".join([f"<div class='colloc-item'>• {c}</div>" for c in cur_word["collocations"]])

        flashcard_html = f"""
        <div class="flashcard-wrapper">
            <label>
                <input type="checkbox" class="flashcard-toggle" id="card_{cur_word['id']}_{st.session_state.card_idx}">
                <div class="flashcard-inner">
                    <!-- MẶT TRƯỚC -->
                    <div class="flashcard-face flashcard-front">
                        <span style="background:rgba(255, 255, 255, 0.85); color:#BE185D; padding:5px 16px; border-radius:99px; font-size:12px; font-weight:700; border: 1px solid #FBCFE8;">{cur_word['lesson']} • #{cur_word['id']} 🌸</span>
                        <div style="flex-grow:1; display:flex; flex-direction:column; justify-content:center; align-items:center;">
                            <h1 class="chinese-word">{cur_word['word']}</h1>
                            <div class="pinyin-word">{cur_word['pinyin']}</div>
                        </div>
                        <div style="color: #BE185D; font-size: 13px; opacity: 0.8;">✨ <b>Chạm nhẹ vào thẻ để lật mặt sau</b></div>
                    </div>
                    <!-- MẶT SAU -->
                    <div class="flashcard-face flashcard-back">
                        <div>
                            <div>
                                <h3 style="margin:0; color:#881337; display:inline;">{cur_word['word']}</h3>
                                <span style="font-size:16px; color:#BE185D; margin-left:8px; font-style:italic;">{cur_word['pinyin']}</span>
                            </div>
                            <div style="color:#059669; font-weight:700; font-size:17px; margin:8px 0 10px 0;">👉 {cur_word['meaning']}</div>
                            <div style="font-size:13px; font-weight:600; color:#475569; margin-bottom:4px;">🔗 Cụm từ hay dùng:</div>
                            {colloc_html}
                            <div class="example-box">💬 <b>Ví dụ thực tế:</b><br>{cur_word['example']}</div>
                        </div>
                        <div style="color: #FB923C; font-size: 13px; text-align: center; margin-top: 10px;">✨ <b>Chạm lại để xem chữ Hán</b></div>
                    </div>
                </div>
            </label>
        </div>
        """
        st.markdown(flashcard_html, unsafe_allow_html=True)

        # HÀNG 3 NÚT ĐIỀU HƯỚNG PASTEL DỄ THƯƠNG
        btn1, btn2, btn3 = st.columns(3)
        with btn1:
            if st.button("🌸 Đã thuộc", type="primary", use_container_width=True):
                st.session_state.learned_ids.add(cur_word["id"])
                st.session_state.failed_ids.discard(cur_word["id"])
                st.session_state.card_idx = (st.session_state.card_idx + 1) % total_words
                st.rerun()
        with btn2:
            if st.button("🌱 Cần ôn lại", use_container_width=True):
                st.session_state.failed_ids.add(cur_word["id"])
                st.session_state.learned_ids.discard(cur_word["id"])
                st.session_state.card_idx = (st.session_state.card_idx + 1) % total_words
                st.rerun()
        with btn3:
            if st.button("⏭️ Thẻ sau", use_container_width=True):
                st.session_state.card_idx = (st.session_state.card_idx + 1) % total_words
                st.rerun()

# ==================== CHẾ ĐỘ 2: TRẮC NGHIỆM TỪNG CÂU ====================
elif mode_choice == "Trắc nghiệm":
    st.markdown(f"##### ✍️ Trắc nghiệm phản xạ ({selected_scope})")

    if len(st.session_state.quiz_list) == 0 or st.button("🎲 Tạo bài kiểm tra mới (10 câu)"):
        sample_size = min(10, len(current_vocab))
        sampled = random.sample(current_vocab, sample_size)
        new_quiz = []
        for item in sampled:
            wrong_pool = list({w["meaning"] for w in VOCAB_DATA if w["meaning"] != item["meaning"]})
            distractors = random.sample(wrong_pool, min(3, len(wrong_pool)))
            options = distractors + [item["meaning"]]
            random.shuffle(options)
            new_quiz.append({
                "id": item["id"],
                "word": item["word"],
                "pinyin": item["pinyin"],
                "correct": item["meaning"],
                "options": options
            })
        st.session_state.quiz_list = new_quiz
        st.session_state.quiz_active_idx = 0
        st.session_state.quiz_answered_correctly = False
        st.session_state.quiz_error_msg = ""
        st.session_state.quiz_wrong_attempts = 0
        st.rerun()

    total_q = len(st.session_state.quiz_list)
    cur_q_idx = st.session_state.quiz_active_idx

    if cur_q_idx >= total_q:
        st.balloons()
        st.success(f"🎉 **Chúc mừng bạn đã hoàn thành xuất sắc toàn bộ {total_q} câu trắc nghiệm!** 🌸")
        st.markdown(f"Tổng số lần chọn nhầm trong cả bài: **{st.session_state.quiz_wrong_attempts} lần**")

        save_history({
            "time": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "name": st.session_state.student_name if st.session_state.student_name else "Ẩn danh",
            "type": "Trắc nghiệm từng câu",
            "scope": selected_scope,
            "score": f"Đạt {total_q}/{total_q} câu (Lỗi: {st.session_state.quiz_wrong_attempts})"
        })

        if st.button("🔄 Luyện tập lại từ đầu", type="primary", use_container_width=True):
            st.session_state.quiz_list = []
            st.rerun()
    else:
        q_item = st.session_state.quiz_list[cur_q_idx]

        st.caption(f"Tiến độ câu hỏi: **Câu {cur_q_idx + 1} / {total_q}** 🎀")
        st.progress((cur_q_idx) / total_q)

        with st.container(border=True):
            st.markdown(f"""
            <h2 style="color:#881337; margin:0 0 6px 0;">{q_item['word']} <span style="font-size:18px; color:#BE185D; font-weight:normal; font-style:italic;">({q_item['pinyin']})</span></h2>
            <p style="color:#475569; margin:4px 0 12px 0; font-size:15px;">👉 Từ trên có nghĩa là gì?</p>
            """, unsafe_allow_html=True)

            selected_answer = st.radio(
                "Lựa chọn đáp án:",
                q_item["options"],
                key=f"radio_q_{cur_q_idx}",
                label_visibility="collapsed"
            )

            if not st.session_state.quiz_answered_correctly:
                if st.button("Kiểm tra đáp án 🌸", type="primary", use_container_width=True):
                    if selected_answer == q_item["correct"]:
                        st.session_state.quiz_answered_correctly = True
                        st.session_state.quiz_error_msg = ""
                        st.session_state.learned_ids.add(q_item["id"])
                        st.rerun()
                    else:
                        st.session_state.quiz_wrong_attempts += 1
                        st.session_state.quiz_error_msg = f"❌ Bạn chọn '{selected_answer}' chưa chính xác. Đừng nản lòng, hãy chọn lại nhé! 💕"
                        st.session_state.failed_ids.add(q_item["id"])
                        st.rerun()

            if st.session_state.quiz_error_msg:
                st.error(st.session_state.quiz_error_msg)

            if st.session_state.quiz_answered_correctly:
                st.success(f"✓ Giỏi quá! **{q_item['word']}** nghĩa là: **{q_item['correct']}** 🌷")
                next_label = "➡️ Câu tiếp theo" if (cur_q_idx + 1 < total_q) else "🏁 Hoàn thành bài kiểm tra"
                if st.button(next_label, type="primary", use_container_width=True):
                    st.session_state.quiz_active_idx += 1
                    st.session_state.quiz_answered_correctly = False
                    st.session_state.quiz_error_msg = ""
                    st.rerun()

# ==================== CHẾ ĐỘ 3: NỐI TỪ ====================
elif mode_choice == "Nối từ":
    st.markdown(f"##### 🧩 Trò chơi Nối từ phản xạ ({selected_scope})")

    if "match_items" not in st.session_state or st.button("🎲 Tạo ván nối từ mới"):
        sample_match = random.sample(current_vocab, min(5, len(current_vocab)))
        words = [w["word"] for w in sample_match]
        meanings = [w["meaning"] for w in sample_match]
        random.shuffle(words)
        random.shuffle(meanings)
        st.session_state.match_items = sample_match
        st.session_state.match_words = words
        st.session_state.match_meanings = meanings
        st.rerun()

    st.caption("Chọn nghĩa tương ứng cho từng từ tiếng Trung:")
    user_match = {}
    with st.form("match_form"):
        for w_text in st.session_state.match_words:
            entry = next(item for item in st.session_state.match_items if item["word"] == w_text)
            st.markdown(f"👉 Từ: <b style='font-size:18px; color:#881337;'>{w_text}</b> <i style='color:#BE185D;'>({entry['pinyin']})</i>", unsafe_allow_html=True)
            user_match[w_text] = st.selectbox(
                f"Nghĩa của {w_text}:",
                ["-- Chọn nghĩa phù hợp --"] + st.session_state.match_meanings,
                key=f"match_{w_text}",
                label_visibility="collapsed"
            )
            st.write("")

        if st.form_submit_button("Kiểm tra kết quả nối từ 🌸", type="primary", use_container_width=True):
            m_score = 0
            for item in st.session_state.match_items:
                if user_match[item["word"]] == item["meaning"]:
                    m_score += 1
                    st.session_state.learned_ids.add(item["id"])
                else:
                    st.session_state.failed_ids.add(item["id"])

            total_m = len(st.session_state.match_items)
            st.success(f"Tuyệt vời! Bạn đã ghép đúng **{m_score}/{total_m}** cặp từ! 🌷")

            save_history({
                "time": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "name": st.session_state.student_name if st.session_state.student_name else "Ẩn danh",
                "type": "Nối từ",
                "scope": selected_scope,
                "score": f"{m_score}/{total_m} cặp"
            })

# ==================== CHẾ ĐỘ 4: MỤC LỤC TỪ (CARD VIEW) ====================
elif mode_choice == "Mục lục từ":
    st.markdown(f"##### 📖 Mục lục từ vựng ({selected_scope})")
    search_txt = st.text_input("🔍 Tìm kiếm từ:", placeholder="Nhập Hán tự, Pinyin hoặc Tiếng Việt...")

    filtered = current_vocab
    if search_txt:
        q = search_txt.strip().lower()
        filtered = [w for w in current_vocab if q in w["word"].lower() or q in w["pinyin"].lower() or q in w["meaning"].lower()]

    st.caption(f"Hiển thị **{len(filtered)}** từ vựng theo dạng thẻ pastel mềm mại:")

    for w in filtered:
        collocs_str = "".join([f"<div class='vocab-card-colloc'>• {c}</div>" for c in w["collocations"]])
        card_html = f"""
        <div class="vocab-card">
            <div class="vocab-card-header">
                <span class="vocab-card-title">{w['word']}</span>
                <span style="font-size:12px; background:#FFE4E6; color:#BE185D; font-weight:700; padding:4px 12px; border-radius:99px;">{w['lesson']} • #{w['id']}</span>
            </div>
            <div class="vocab-card-pinyin">{w['pinyin']}</div>
            <div class="vocab-card-meaning">➔ {w['meaning']}</div>
            {collocs_str}
            <div class="vocab-card-example">
                💬 {w['example']}
            </div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)

# ==================== CHẾ ĐỘ 5: LỊCH SỬ ====================
elif mode_choice == "Lịch sử":
    st.markdown("##### 📊 Lịch sử ôn tập của bạn")
    h_data = load_history()

    if not h_data:
        st.info("Chưa có lịch sử làm bài. Hãy thử một bài ở phần 'Trắc nghiệm' hoặc 'Nối từ' để lưu nhật ký học tập nhé! 💕")
    else:
        df_h = pd.DataFrame(h_data)
        df_h.columns = ["Thời gian", "Học viên", "Chế độ", "Phạm vi", "Kết quả"]
        st.dataframe(df_h, use_container_width=True, hide_index=True)

        if st.button("🗑️ Xóa toàn bộ lịch sử", type="secondary"):
            if os.path.exists(HISTORY_FILE):
                os.remove(HISTORY_FILE)
            st.rerun()
