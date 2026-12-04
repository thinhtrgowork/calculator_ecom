import streamlit as st
import pandas as pd
st.markdown("""
<style>
/* ===== BASE ===== */
body { background:#f5f7fb; color:#111827; }
.block-container { padding-top:2rem; }
.section-title { font-size: 24px; font-weight:700; margin-bottom:12px; }

/* ===== RESULT CARD ===== */
.result-card {
    position:relative;
    background:#fff;
    padding:22px;
    border-radius:18px;
    border:1px solid #e5e7eb;
    box-shadow:0 10px 20px rgba(0,0,0,.05);
    transition:.25s;
    overflow:hidden;
}
.result-card:hover {
    transform:translateY(-4px);
    box-shadow:0 18px 36px rgba(0,0,0,.08);
}
.result-card::before {
    content:"";
    position:absolute;
    left:0; top:0;
    width:6px; height:100%;
}

/* ===== RESULT CONTENT ===== */
.result-header {
    display:flex;
    justify-content:space-between;
    margin-bottom:12px;
}
.result-title {
    font-size:13px;
    font-weight:600;
    color:#6b7280;
    letter-spacing:.04em;
    text-transform:uppercase;
}
.result-icon {
    width:36px; height:36px;
    border-radius:50%;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:18px;
}
.result-value {
    font-size:30px;
    font-weight:800;
    margin-bottom:4px;
}
.sub-note { font-size:12px; color:#6b7280; }

/* ===== COLOR VARIANTS ===== */
.profit-positive { color:#16a34a; }
.profit-negative { color:#dc2626; }
.margin-color { color:#2563eb; }
.cost-color { color:#f59e0b; }

.card-profit::before { background:linear-gradient(#22c55e,#16a34a); }
.card-margin::before { background:linear-gradient(#3b82f6,#2563eb); }
.card-cost::before { background:linear-gradient(#fbbf24,#f59e0b); }

.card-profit .result-icon { background:rgba(34,197,94,.12); }
.card-margin .result-icon { background:rgba(59,130,246,.12); }
.card-cost .result-icon { background:rgba(251,191,36,.18); }

/* ===== SIDEBAR ===== */
section[data-testid="stSidebar"] {
    background:linear-gradient(#fff,#fafafa);
    border-right:1px solid #e5e7eb;
}
section[data-testid="stSidebar"] .block-container {
    padding:1.25rem;
}

/* ===== BADGE & FEE ===== */
.badge {
    display:inline-block;
    padding:3px 10px;
    border-radius:999px;
    font-size:11px;
    font-weight:600;
}
.badge-normal { background:#dcfce7; color:#166534; }
.badge-mall { background:#fee2e2; color:#991b1b; }

.fee-highlight {
    margin-top:10px;
    padding:10px 12px;
    border-radius:12px;
    background:#f8fafc;
    border:1px dashed #e5e7eb;
    font-size:13px;
}
            /* ---------- SHOP TYPE PILLS ---------- */
.shop-pill-group {
    display:flex;
    gap:12px;
}

.shop-pill {
    flex:1;
    text-align:center;
    padding:12px 0;
    border-radius:14px;
    font-size:14px;
    font-weight:700;
    cursor:pointer;
    border:1px solid #e5e7eb;
    background:#f8fafc;
    color:#475569;
}

.shop-pill.active-normal {
    background:#e0f2fe;
    border-color:#38bdf8;
    color:#0369a1;
}

.shop-pill.active-mall {
    background:#ffe4e6;
    border-color:#fb7185;
    color:#be123c;
}

.shop-desc {
    font-size:12px;
    color:#64748b;
    margin-top:6px;
    text-align:center;
}
            /* Sidebar container */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fc, #eef1f6);
}


/* Hover */
div[role="radiogroup"] > label:hover {
    border-color: #d0d5dd;
}

/* Selected */
div[role="radiogroup"] > label[data-checked="true"] {
    border-color: #6366f1;
    background: #eef2ff;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.metric-card {
    background: #f8fafc;
    padding: 12px;
    border-radius: 18px;
    border: 1px solid #e2e8f0;
    margin-top: 10px;
}

.metric-label {
    font-size: 13px;
    color: #64748b;
    font-weight: 600;
    margin-bottom: 6px;
}

.metric-value {
    font-size: 18px;
    font-weight: 800;
    color: #111827;
}

.main-price {
    font-size: 18px;
    color: #ff0050;
}

.final-price {
            font-size: 28px;
    color: #16a34a;
}
</style>
""", unsafe_allow_html=True)


# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="TikTok Profit Calculator",
    layout="wide"
)

st.markdown("""
<style>
.platform-btn {
    width: 100%;
    padding: 14px 0;
    border-radius: 16px;
    border: 1px solid #e5e7eb;
    font-size: 16px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    cursor: pointer;
    background: #ffffff;
    transition: all 0.25s ease;
}

.platform-btn img {
    height: 22px;
}

.platform-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(0,0,0,0.08);
}

/* TikTok */
.platform-tiktok.active {
    background: linear-gradient(90deg, #ff0050, #00f2ea);
    color: white;
    border: none;
}

/* Shopee */
.platform-shopee.active {
    background: linear-gradient(90deg, #ee4d2d, #ff7337);
    color: white;
    border: none;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🛒 Nền tảng")

    if "platform" not in st.session_state:
        st.session_state.platform = "TikTok"

    col1, col2 = st.columns(2)

    with col1:
        if st.button("➡️ TikTok",  width="stretch"):
            st.session_state.platform = "TikTok"

    with col2:
        if st.button("➡️ Shopee",  width="stretch"):
            st.session_state.platform = "Shopee"

    platform = st.session_state.platform

df_shopee = pd.DataFrame({
    "Order ID": ["SP001", "SP002"],
    "Doanh thu": [900000, 1200000],
    "Trạng thái": ["Hoàn tất", "Đã hủy"]
})

if platform == "TikTok":
    # ======================
    # DATA NGÀNH HÀNG
    # ======================
    categories = pd.DataFrame([
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Tương & hỗn hợp gia vị nấu ăn', "fee": 0.1150},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Tấm làm mát', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Bàn phím & Vỏ bàn di chuột', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Bàn phím & Chuột', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Pin máy tính xách tay', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Bộ sạc & Bộ điều hợp máy tính xách tay', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Vỏ & Ốp máy tính xách tay', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Giá đỡ & Khay để máy tính xách tay', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Tấm lót chuột', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Hub USB & Đầu đọc thẻ', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị ngoại vi & Phụ kiện - Webcam', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Đĩa nhỏ gọn', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Ổ flash & Cáp OTG', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Hộp đựng đĩa cứng & Trạm lưu trữ', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Ổ cứng', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Thẻ Micro SD', "fee": 0.1150},
        {"category":
            'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Bộ nhớ đính kèm mạng (NAS)', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - Phần mềm', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Phần mềm & Bộ nhớ - SSD', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Cáp & Phụ Kiện', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Quạt & Tản nhiệt', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Card đồ họa', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Thiết bị giám sát', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Bo mạch chủ', "fee": 0.0650},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Ổ quang', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Vỏ máy tính', "fee": 0.0650},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Bộ cấp nguồn', "fee": 0.0650},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Bộ xử lý', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - RAM', "fee": 0.0650},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - Card âm thanh', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Linh kiện máy tính để bàn & máy tính xách tay - UPS & Ổn áp', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Máy tính để bàn, Máy tính xách tay & Máy tính bảng - Máy vi tính đồng bộ', "fee": 0.0250},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Máy tính để bàn, Máy tính xách tay & Máy tính bảng - Máy tính để bàn', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Máy tính để bàn, Máy tính xách tay & Máy tính bảng - Máy tính xách tay', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Máy tính để bàn, Máy tính xách tay & Máy tính bảng - Máy chủ', "fee": 0.0250},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Công tắc KVM', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Modem & Bộ định tuyến không dây', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Cáp & Đầu nối mạng', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Công tắc mạng & PoE', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Bộ điều hợp Powerline', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Máy chủ in', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Bộ lặp', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Các thành phần mạng - Bộ điều hợp không dây & Card mạng', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Dụng cụ in 3D', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Thiết bị chấm công & Kiểm soát truy cập', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Thiết bị in ấn quảng cáo', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy quét mã vạch', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Thiết bị Âm thanh & Video hội nghị', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy fax', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Hộp mực in dạng lỏng & bột', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy in nhãn', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy cán màng', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy đếm tiền', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Bộ phận thiết bị văn phòng', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy hủy giấy', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy in & Máy scan', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Thiết bị bán lẻ thông minh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Máy tính & Thiết bị Văn phòng - Thiết bị văn phòng - Máy đánh chữ', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Thiết bị vệ sinh', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Bộ phận của thiết bị thương mại', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Bếp lò thương mại', "fee": 0.1100},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Quạt & Thiết bị hút', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Thiết bị chế biến thực phẩm', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Thiết bị giặt là', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị thương mại - Thiết bị làm lạnh', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy làm mát', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy lọc không khí', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy trả lời', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy sấy quần áo & giày', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy là hơi', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy hút ẩm', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Chăn điện', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Cây lau nhà chạy bằng điện', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy đánh bóng giày điện', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Chổi điện cọ rửa', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy lau cửa sổ chạy bằng điện', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy diệt muỗi điện tử', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Quạt', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy sấy tay', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy sưởi', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy tiệt trùng gia đình', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Các bộ phận của thiết bị gia dụng', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy tạo độ ẩm', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Bàn là', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy tẩy xơ vải', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng - Máy hút bụi & Robot quét nhà', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy làm bánh mì', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy pha cà phê & Phụ kiện', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Lò nướng để bàn', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Bếp điện & gas', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy hấp điện', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Bếp nướng điện', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Bình nóng lạnh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Ấm điện', "fee": 0.1150},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy xay chế biến thực phẩm', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy xử lý chất thải thực phẩm', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Nồi chiên không dầu', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Công cụ làm đá', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Bếp từ', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy ép trái cây & Máy xay sinh tố', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Các bộ phận của dụng cụ nhà bếp', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Lò vi sóng', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy trộn', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Nồi cơm & Nồi áp suất', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy làm soda', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Thiết bị nhà bếp chuyên dụng', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Lò nướng bánh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy hút chân không', "fee": 0.1250},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Máy làm mát & Máy lấy nước', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Dụng cụ nhà bếp - Bộ lọc nước', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Máy điều hoà', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Tủ mát đựng đồ uống', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Máy rửa bát', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Bộ phận & phụ kiện của thiết bị lớn', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Lò nướng, Bếp gas & Bếp từ', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Máy điều hòa di động', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Máy hút mùi', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Tủ lạnh & Tủ đông', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Đầu thu kỹ thuật số', "fee": 0.0650},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Ti vi', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Máy giặt & Máy sấy', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Đồ gia dụng lớn - Bình nước nóng', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Thiết bị gia dụng - Thiết bị gia dụng tân trang - Thiết Bị Gia Dụng Đã Được Tân Trang', "fee": 0.0900},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Amply & Bàn trộn', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Phụ kiện âm thanh & video', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Máy thu AV', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Đầu đĩa CD & DVD', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Tai nghe trong & Tai nghe', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Hệ thống rạp chiếu phim tại nhà', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Micrô', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Máy nghe nhạc MP3 & MP4', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Máy chiếu', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Radio & Máy cassette', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Loa', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Máy ghi âm', "fee": 0.0850},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Âm thanh & Video - Bộ đàm', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Camera hành động', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Phụ kiện camera', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Bảo quản camera', "fee": 0.1150},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Ống kính máy ảnh', "fee": 0.0800},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Drone & Phụ kiện', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Máy ảnh DSLR', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Máy phim', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Camera chụp ảnh lấy liền', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Camera không gương lật', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Camera ngắm & chụp', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Hệ thống & Camera an ninh', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Camera & Nhiếp ảnh - Máy quay video', "fee": 0.0550},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Bút thông minh & kỹ thuật số', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Từ điển điện tử', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Bộ phận & phụ kiện thiết bị giáo dục', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Thiết bị học tập điện tử', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Sổ tay điện tử', "fee": 0.0600},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Máy đọc sách điện tử', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Bút & Thiết bị đọc', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị giáo dục - Bảng viết điện tử', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Chơi game & Bảng điều khiển - Phụ kiện bảng điều khiển', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Chơi game & Bảng điều khiển - Bảng điều khiển trò chơi cầm tay', "fee": 0.0700},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Chơi game & Bảng điều khiển - Bảng điều khiển trò chơi video tại nhà', "fee": 0.0700},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Chơi game & Bảng điều khiển - Trò chơi điện tử', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Cáp, Bộ sạc & Bộ điều hợp', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Ốp, miếng bảo vệ màn hình & miếng dán', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Thiết bị casting', "fee": 0.1150},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Ống kính & Đèn flash di động', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Bộ phận của điện thoại di động', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Pin điện thoại', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Giá đỡ & Chân đỡ điện thoại', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Dây đeo & Móc treo điện thoại', "fee": 0.1400},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Pin ѕạc dự phòng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Phụ kiện chụp ảnh chân dung', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện điện thoại - Thẻ sim & Phụ kiện', "fee": 0.1050},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Điện thoại & Máy tính bảng - Điện thoại di động', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Điện thoại & Máy tính bảng - Máy tính bảng', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Đồ điện tử tân trang - Máy Chơi Game & Máy Chơi Game Đã Được Tân Trang', "fee": 0.0700},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Vòng đeo tay thể thao thông minh', "fee": 0.1000},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Thiết bị định vị GPS', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Kính thông minh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Đồng hồ thông minh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Thiết bị VR', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Thiết bị thông minh & Thiết bị đeo - Phụ kiện đeo', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Bút cảm ứng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Túi đựng máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Bộ sạc & Bộ điều hợp máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Vỏ & Ốp máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Bàn phím máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Bộ phận máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Cường lực máy tính bảng', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện máy tính bảng & máy tính - Giá đỡ & đế máy tính bảng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Wi-Fi bỏ túi', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Sạc pin đa năng', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Quạt USB & di động', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Đèn USB & di động', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Máy hút chân không USB', "fee": 0.1350},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy vi tính đồng bộ', "fee": 0.0250},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy ảnh', "fee": 0.0750},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy tính để bàn', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy tính xách tay', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Điện thoại di động', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy chủ', "fee": 0.0250},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Điện thoại & Đồ điện tử đã được tân trang lại - Máy tính bảng', "fee": 0.0200},
        {"category": 'Thiết bị điện tử - Đã qua sử dụng - Đồng hồ - Đồng hồ thông minh', "fee": 0.0950},
        {"category": 'Thiết bị điện tử - Sản phẩm trực tuyến - Viễn thông - E-SIM', "fee": 0.1050},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Thắt lưng', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Kẹp & Trâm cài cổ áo', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Khuy măng sét', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Chụp tai', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Khẩu trang & phụ kiện', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Bộ phụ kiện thời trang', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Găng tay', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Khăn tay', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Mũ', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Khăn quàng cổ & Khăn choàng', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện quần áo - Cà vạt & Nơ cà vạt', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Lắc chân', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Trang sức cơ thể', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Vòng tay & Lắc tay', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Hạt charm & Mặt dây chuyền', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Hoa tai', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Bộ điều chỉnh & Bảo vệ trang sức', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Bộ trang sức', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Dây chuyền', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phục sức & phụ kiện - Nhẫn', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Batik', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Canvas', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Cotton', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Denim', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Kain Pasang', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Ren', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Da', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Polyester', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Songket', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Nhung, Lụa & Satin', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện thời trang - Vải may váy - Len', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện thời trang - Kính mắt - Gọng & Kính', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Kính mắt - Hộp kính & Phụ kiện', "fee": 0.1450},
        {"category": 'Thời trang - Phụ kiện thời trang - Kính mắt - Kính râm', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Đồng hồ & Phụ kiện - Đồng hồ cặp đôi', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Đồng hồ & Phụ kiện - Đồng hồ nam', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Đồng hồ & Phụ kiện - Đồng hồ unisex', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Đồng hồ & Phụ kiện - Phụ kiện đồng hồ', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Đồng hồ & Phụ kiện - Đồng hồ nữ', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cài đầu - Kẹp tóc & Ghim cài tóc', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cài đầu - Bờm & Dây buộc tóc', "fee": 0.1550},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cài đầu - Băng đô', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cài đầu - Phụ kiện cài đầu & Vương miện', "fee": 0.1550},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc nối & phụ kiện tóc giả', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren 360 bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren tùy chỉnh bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc nối bằng tóc thật & kẹp', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren toàn bộ đầu bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren toàn bộ đầu bằng tóc thật làm bằng máy', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Đuôi tóc giả lót ren bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc mái giả lót ren bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren gốc lụa bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren phần T bằng tóc thật', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả lót ren bện tổng hợp', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả phục sức tổng hợp', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc nối tổng hợp & kẹp', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc giả toàn bộ đầu làm bằng máy', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Nối tóc & tóc giả - Tóc mái giả lót ren tổng hợp', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cưới - Thắt lưng chú rể', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cưới - Mahr', "fee": 0.1500},
        {"category": 'Thời trang - Phụ kiện thời trang - Phụ kiện cưới - Phụ kiện nam truyền thống', "fee": 0.1550},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Vòng tay & Lắc chân hổ phách', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Phụ kiện quần áo bằng hổ phách', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Đồ trang trí bằng hổ phách', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Khuyên tai hổ phách', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Bộ trang sức hổ phách', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Dây chuyền & Mặt dây chuyền hổ phách', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Nhẫn hổ phách', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hổ phách - Hổ phách bán thành phẩm', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Vòng tay & Lắc chân đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Phụ kiện quần áo bằng đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Khuyên tai đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Bộ trang sức bằng đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Dây chuyền & Mặt dây chuyền đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá quý nhân tạo - Nhẫn đá quý nhân tạo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Vòng tay & Lắc chân kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Phụ kiện quần áo kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Khuyên tai kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Bộ trang sức kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Dây chuyền & Mặt dây chuyền kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Nhẫn kim cương', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Kim cương - Mahr', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Vòng tay & Lắc chân vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Phụ kiện quần áo bằng vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Đồ trang trí bằng vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Khuyên tai vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Bộ trang sức bằng vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Dây chuyền & Mặt dây chuyền vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Nhẫn vàng', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Mahr', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Vàng - Vàng bán thành phẩm', "fee": 0.0900},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Vòng tay & Lắc chân ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Phụ kiện quần áo ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Đồ trang trí bằng ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Khuyên tai ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Bộ trang sức ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Dây chuyền & Mặt dây chuyền ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Nhẫn ngọc bích', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc bích - Ngọc bích bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Vòng tay & Lắc chân Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Phụ kiện quần áo bằng Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Đồ trang trí bằng Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Khuyên tai Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Bộ trang sức Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Dây chuyền & Mặt dây chuyền Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Nhẫn Mellite', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Mellite - Mellite bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Vòng tay & Lắc chân pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Phụ kiện quần áo pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Đồ trang trí bằng pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Khuyên tai pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Bộ trang sức pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Dây chuyền & Mặt dây chuyền pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Nhẫn pha lê tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê tự nhiên - Pha lê tự nhiên bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Vòng tay & Lắc chân pha lê không phải tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Phụ kiện quần áo pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Đồ trang trí bằng pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Khuyên tai pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Bộ trang sức pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Dây chuyền & Mặt dây chuyền pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Nhẫn pha lê không tự nhiên', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Pha lê không tự nhiên - Pha lê không tự nhiên bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Vòng tay & Lắc chân ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Phụ kiện quần áo ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Đồ trang trí bằng ngọc trai', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Khuyên tai ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Bộ trang sức ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Dây chuyền & Mặt dây chuyền ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Nhẫn ngọc trai', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Ngọc trai - Ngọc trai bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Vòng tay & Lắc chân bằng bạch kim & vàng Carat', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Phụ kiện quần áo bạch kim & vàng Carat', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Khuyên tai bạch kim & vàng Carat', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Bộ trang sức bạch kim & vàng Carat', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Dây chuyền & Mặt dây chuyền bằng bạch kim & vàng Carat', "fee": 0.1350},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạch kim & Vàng Carat - Nhẫn bạch kim & vàng Carat', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Vòng tay & Lắc chân Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Phụ kiện quần áo bằng Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Khuyên tai Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Bộ trang sức Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Dây chuyền & Mặt dây chuyền Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Nhẫn Hồng ngọc, Sapphire & Ngọc lục bảo', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Hồng ngọc, Sapphire & Ngọc lục bảo - Hồng ngọc, Sapphire & Ngọc lục bảo bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Đá bán quý bán thành phẩm', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Vòng tay & Lắc chân bằng đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Phụ kiện quần áo bằng đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Khuyên tai bằng đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Bộ trang sức bằng đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Dây chuyền & Mặt dây chuyền bằng đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Đá bán quý - Nhẫn đá bán quý', "fee": 0.1300},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Bạc bán thành phẩm', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Vòng tay & Lắc chân bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Phụ kiện quần áo bằng bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Đồ trang trí bằng bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Khuyên tai bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Bộ trang sức bằng bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Dây chuyền & Mặt dây chuyền bạc', "fee": 0.1400},
        {"category": 'Thời trang - Phụ kiện trang sức & Phái sinh - Bạc - Nhẫn bạc', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Phụ kiện túi - Móc treo túi', "fee": 0.1550},
        {"category": 'Thời trang - Hành lý & Túi xách - Phụ kiện túi - Túi nhiều ngăn', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Phụ kiện túi - Quai xách & Dây đeo dạng xích', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Phụ kiện túi - Móc treo & Khăn cột túi', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Phụ kiện túi - Vệ sinh & Bảo quản', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Ba lô', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Túi làm mát', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Túi đựng máy tính xách tay', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Túi đựng hộp cơm', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Túi đựng đồ trang điểm', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Các túi mua sắm', "fee": 0.1450},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi đa năng - Túi đựng đồ vệ sinh', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Hành lý & Túi du lịch - Hành lý', "fee": 0.1250},
        {"category": 'Thời trang - Hành lý & Túi xách - Hành lý & Túi du lịch - Phụ kiện hành lý', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Hành lý & Túi du lịch - Bìa & Ví đựng hộ chiếu', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Hành lý & Túi du lịch - Túi du lịch', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Hành lý & Túi du lịch - Ví đựng thẻ', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Ba lô', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Cặp tài liệu', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Túi ví cầm tay', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Túi đeo chéo & Túi đeo vai', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Túi bao tử & Túi thắt lưng', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Túi tote', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nam - Ví', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Túi ví cầm tay & Túi ví đeo cổ tay', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Túi đeo chéo & Túi đeo vai', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Túi bao tử & Túi thắt lưng', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Túi xách', "fee": 0.1400},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Túi tote', "fee": 0.1500},
        {"category": 'Thời trang - Hành lý & Túi xách - Túi xách nữ - Ví', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần nam - Quần jean', "fee": 0.1300},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần nam - Quần dài', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần nam - Quần short', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ ngủ & đồ mặc nhà cho nam - Áo liền quần rộng', "fee": 0.1450},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ ngủ & đồ mặc nhà cho nam - Áo choàng tắm & Áo choàng', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ ngủ & đồ mặc nhà cho nam - Áo ngủ', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ ngủ & đồ mặc nhà cho nam - Bộ ngủ', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần áo nam Nam Á - Áo Kurta', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần áo nam Nam Á - Áo sơ mi', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Quần áo nam Nam Á - Quần dài', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Trang phục đặc biệt dành cho nam - Trang phục & Phụ kiện', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Trang phục đặc biệt dành cho nam - Trang phục truyền thống', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Trang phục đặc biệt dành cho nam - Quần áo bảo hộ lao động & Đồng phục', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Bộ vét và quần yếm nam - Bộ', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Bộ vét và quần yếm nam - Bộ vét', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Bộ vét và quần yếm nam - Quần yếm', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo hoodie & Áo len', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo khoác & Áo choàng', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Hàng dệt kim', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo Polo', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo sơ mi', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo thun', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo gi lê', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Áo nam - Áo gilê và Áo gilet', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ lót nam - Áo gi lê', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ lót nam - Đồ giữ ấm mặc bên trong', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ lót nam - Đồ lót', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nam & Đồ lót - Đồ lót nam - Tất', "fee": 0.1500},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Áo Kaftan', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Khăn trùm đầu đội ngay', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Khăn trùm dài che đầu, cổ và vai (Khimar)', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Niqab', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Khăn quàng cổ Pashmina', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Khăn trùm đầu vuông', "fee": 0.1400},
        {"category":
            'Thời trang - Thời trang Hồi giáo - Khăn trùm đầu che đầu và cổ (Hijab) - Khăn trùm tóc', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Phụ kiện Hồi giáo - Găng tay ống', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Phụ kiện Hồi giáo - Ghim cài khăn trùm đầu', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Phụ kiện Hồi giáo - Tất', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ thể thao Hồi giáo - Đồ bơi Hồi giáo', "fee": 0.1500},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ thể thao Hồi giáo - Bộ quần áo thể thao Hồi giáo', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục trẻ em Hồi giáo - Trang phục bé trai Hồi giáo', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục trẻ em Hồi giáo - Trang phục bé gái Hồi giáo', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục trẻ em Hồi giáo - Khăn trùm đầu cho trẻ em', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục đàn ông Hồi giáo - Koko & Áo', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục đàn ông Hồi giáo - Áo choàng', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục đàn ông Hồi giáo - Quần dài', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ mặc ngoài - Áo cardigan', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ mặc ngoài - Áo choàng', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ mặc ngoài - Áo khoác', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ mặc ngoài - Áo mưa', "fee": 0.1500},
        {"category": 'Thời trang - Thời trang Hồi giáo - Đồ mặc ngoài - Áo gilê', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Mukena', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Peci', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Thảm cầu nguyện', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Bộ đồ cầu nguyện', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Áo khoác cầu nguyện', "fee": 0.1450},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Sarong', "fee": 0.1450},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục & trang bị cầu nguyện - Tasbih', "fee": 0.1450},
        {"category": 'Thời trang - Thời trang Hồi giáo - Thiết bị Umroh - Y phục Ihram', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Thiết bị Umroh - Gói Umroh', "fee": 0.1450},
        {"category": 'Thời trang - Thời trang Hồi giáo - Thiết bị Umroh - Bộ áo sơ mi trắng', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Abaya', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Bộ đồ', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Bộ đồ cho cặp đôi', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Váy', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Bộ đồ cho gia đình', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Gamis', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Áo liền quần', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Quần legging', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Quần Palazzo', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Áo choàng', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Áo sơ mi và áo blouse', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Chân váy', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Áo Tunic', "fee": 0.1400},
        {"category": 'Thời trang - Thời trang Hồi giáo - Trang phục phụ nữ Hồi giáo - Khuy măng sét & khuy trong', "fee": 0.1450},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Ba lô', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Phụ kiện túi xách', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi đeo hông', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi xô', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Ví cầm tay & ví đeo cổ tay', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi đeo chéo', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi đưa thư Túi xách', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi mini', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi chuyên nghiệp & công nghệ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi đeo vai', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Đồ da nhỏ', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi xách tay', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Túi xách - Túi xách', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Thắt lưng', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Trang sức & phụ kiện thời trang', "fee": 0.1300},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Gọng & Kính', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Găng tay', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Phụ kiện cài đầu', "fee": 0.1300},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Mũ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Trang Sức Cao Cấp', "fee": 0.1300},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thời trang - Kính râm', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Bốt', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Phụ kiện giày dép', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Giày cao gót', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Giày tây nam', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Dép xăng đan', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Giày thể thao', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Giày dép - Giày bệt nữ', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Hành lý & Du lịch - Hành lý', "fee": 0.1200},
        {"category": 'Thời trang - Đã qua sử dụng - Hành lý & Du lịch - Phụ kiện hành lý', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Hành lý & Du lịch - Túi đựng đồ vệ sinh', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Hành lý & Du lịch - Túi du lịch', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Quần nam', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Áo khoác nam', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Áo len, áo cardigan & áo hoodie nam', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Đồ thể thao nam', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Bộ vest & quần yếm nam', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Đồ bơi & đồ đi biển nam', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nam - Áo nam', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Phụ kiện câu cá', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Con lăn massage', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Bóng Golf', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Câu lạc bộ golf', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Cọc và dụng cụ đánh dấu gôn', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Phụ kiện thể thao - Dây kéo đàn hồi', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Đồng hồ - Đồng hồ tự động', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Đồng hồ - Đồng Hồ Cơ', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Đồng hồ - Đồng hồ thạch anh', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Đồng hồ - Phụ kiện đồng hồ', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Quần nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Váy nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Áo khoác & áo choàng nữ', "fee": 0.1400},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Áo len, áo cardigan & áo hoodie nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Đồ lót, đồ ngủ & đồ mặc nhà nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Giày thể thao nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Bộ vest & quần yếm nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Đồ bơi & đồ đi biển nữ', "fee": 0.1500},
        {"category": 'Thời trang - Đã qua sử dụng - Thời trang nữ - Áo nữ', "fee": 0.1500},
        {"category": 'Thời trang - Giày - Giày nam - Giày thể thao đơn giản', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày đi dự tiệc', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Bốt', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày oxford', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày hở gót & Guốc', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Dép xăng đan & Dép tông', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày lười & giày đế bằng', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Dép lê', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày cưới', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nam - Giày lao động & bảo hộ', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Vệ sinh & Bảo quản', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Lót giày & Lót gót chân', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Lót bảo vệ mũi giày & bốt', "fee": 0.1450},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Phụ kiện trang trí giày', "fee": 0.1450},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Đón gót & Phom giày', "fee": 0.1450},
        {"category": 'Thời trang - Giày - Phụ kiện giày - Dây giày', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Giày thể thao đơn giản', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Đế bằng', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Cao gót', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Giày Mary Jane', "fee": 0.1500},
        {"category": 'Thời trang - Giày - Giày nữ - Giày hở gót & Guốc', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Giày oxford', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Dép xăng đan & Dép tông', "fee": 0.1500},
        {"category": 'Thời trang - Giày - Giày nữ - Giày lười', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Dép lê', "fee": 0.1500},
        {"category": 'Thời trang - Giày - Giày nữ - Bốt', "fee": 0.1400},
        {"category": 'Thời trang - Giày - Giày nữ - Giày lao động & bảo hộ', "fee": 0.1400},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng bầu dục Mỹ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng ném Mỹ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Cầu lông', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng chày', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng rổ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bida & Snooker', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bowling', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng gậy', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Khúc côn cầu', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng đá', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng đá trong nhà', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Golf', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng ném', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng lưới', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Vợt tennis', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Mã cầu', "fee": 0.1250},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng bầu dục Rugby', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng mềm', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng quần', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng bàn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Tennis', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị các môn thể thao bóng - Bóng chuyền', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Ống nhòm & Kính thiên văn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Đồ dùng bếp cắm trại', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Nội thất cắm trại', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - La bàn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Võng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Gậy đi bộ đường dài', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Dao & Bộ dụng cụ sinh tồn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Đèn cắm trại', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - vệ sinh cắm trại', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Thảm & Giỏ dã ngoại', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Túi ngủ & Bộ chăn ga gối đệm', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Lều & Phụ kiện', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Máy lọc nước, máy lọc và bảo quản', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Bóng bầu dục Mỹ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Bóng rổ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Bóng gậy', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Chơi game', "fee": 0.1400},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Golf', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Giải bóng đá Ngoại hạng Anh', "fee": 0.1400},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Cửa hàng dành cho người hâm mộ - Tennis', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Tập bụng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Thiết bị tập luyện sự nhanh nhạy', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Thiết bị tập thể hình dưới nước', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Thiết bị tập luyện cân bằng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Vòng lắc eo', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Phụ kiện máy tập thể dục', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Máy tập thể hình', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Bóng tập gym', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Bộ tập tăng cường sức mạnh cho tay', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Xà đơn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Dây kéo đàn hồi', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Xe trượt scooter & Xe ngồi lái', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Dây nhảy', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Thảm thể thao', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Bộ dây tập kháng lực', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Giàn nhún', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị tập thể hình - Tập tạ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Thể dục nhịp điệu', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Trò chơi giả lập quân sự nhập vai', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Bắn cung', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Ba lê & Khiêu vũ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Quyền anh & Võ thuật', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Nhảy cổ vũ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Leo núi', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Phi tiêu', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Thể thao đĩa bay', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Thể thao điện tử', "fee": 0.1400},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Cưỡi ngựa', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Đấu kiếm', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Câu cá', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Thể dục dụng cụ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Săn bắn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Giải trí trong nhà', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Trượt patin', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Judo', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Võ Karate', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Côn nhị khúc', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Bắn súng sơn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Đua', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Chạy', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Trượt ván', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Nhảy dù', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Taekwondo', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Điền kinh trong sân vận động', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Ba môn phối hợp', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Đấu vật', "fee": 0.1250},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Yoga & Pilates', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Đồ khiêu vũ & Trang phục khiêu vũ', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Quần jogger', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Trang phục thể thao trẻ em', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Đồ bơi trẻ em', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo bơi dài tay', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo mưa thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Đồ lót giữ ấm thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Quần legging thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo lót thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Bộ quần áo thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Váy liền thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Đồ mặc ngoài theo phong cách thể thao & áo hoodie', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Quần short thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Chân váy thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo thun thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Quần áo lót thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ thể thao & ngoài trời - Áo khoác thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Trang bị cho huấn luyện viên & trọng tài', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Khăn che mặt & khẩu trang', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Túi thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Phấn viết tay', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Áo phao cứu hộ', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Máy đếm bước chân', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Đồ bảo hộ', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Mũ thể thao & ngoài trời', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Kính mắt thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Găng tay thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Băng đô thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Túi đựng giày', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Ống tay thể thao & hỗ trợ', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Tất thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Băng thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Bình nước thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Vòng tay thể thao', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Đồng hồ bấm giờ và đồng hồ hẹn giờ', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Mũ bơi', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Phụ kiện thể thao & ngoài trời - Danh hiệu, huy chương & giải thưởng', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày cầu lông', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày bóng chày', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày bóng rổ', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày đạp xe', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày khiêu vũ', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày bóng đá', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày futsal', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày chơi gôn', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày đi bộ đường dài', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày thể thao trẻ em', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày trượt băng & trượt patin', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày chạy bộ', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày trượt ván', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Phụ kiện giày thể thao', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày sandal thể theo', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày chơi tennis', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày tập luyện & Giày tập gym', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày bóng chuyền', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày đi bộ', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Giày thể thao - Giày lội nước', "fee": 0.1300},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Bikini', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Quần lót', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Đồ mặc đi biển', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Đồ bơi một mảnh', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Đồ bơi chuyên nghiệp', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Đồ bơi dài tay', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Quần bơi ngắn và quần bơi', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Váy bơi', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Tankini', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Đồ bơi, đồ lướt sóng & đồ lặn - Đồ lặn', "fee": 0.1500},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Chèo thuyền', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Chèo ca nô', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Lặn', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Chèo kayak', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Lướt ván diều', "fee": 0.1250},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Chèo thuyền', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Đi thuyền', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Chèo ván đứng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Lướt ván', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Bơi lội', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Bóng nước', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Trượt nước & Lướt ván ca nô', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao dưới nước - Lướt ván buồm', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Bi đá trên băng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Khúc côn cầu trên băng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Trượt băng', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Trượt tuyết', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Trượt ván', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Trượt ván trên tuyết', "fee": 0.1200},
        {"category": 'Thời trang - Thể thao & Ngoài trời - Thiết bị thể thao mùa đông - Trượt tuyết bằng giầy', "fee": 0.1200},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Quần nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Váy nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Đồ Ngủ & Đồ Mặc Nhà Nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Quần Áo Đặc Biệt Dành Cho Nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Bộ & Áo Vest Nữ', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Áo nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ sưu tập thể thao - Đồ Lót Nữ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Quần jean', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Quần legging', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Quần dài', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Quần phối chân váy & quần short váy', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Quần short', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần nữ - Chân váy', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Váy nữ - Váy phù dâu', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Váy nữ - Váy thường mặc', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Váy nữ - Váy dự tiệc', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Váy nữ - Váy cưới', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ ngủ & đồ mặc nhà cho nữ - Áo choàng tắm & Áo choàng', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ ngủ & đồ mặc nhà cho nữ - Váy ngủ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ ngủ & đồ mặc nhà cho nữ - Áo liền quần rộng', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ ngủ & đồ mặc nhà cho nữ - Bộ ngủ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần áo nữ Nam Á - Váy', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần áo nữ Nam Á - Quần Salwar Áo Kameez', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần áo nữ Nam Á - Áo Sari', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Quần áo nữ Nam Á - Bộ vest', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Trang phục đặc biệt dành cho nữ - Trang phục & Phụ kiện', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Trang phục đặc biệt dành cho nữ - Trang phục truyền thống', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Trang phục đặc biệt dành cho nữ - Quần áo bảo hộ lao động & Đồng phục', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ vét và quần yếm nữ - Bộ đồ cho cặp đôi', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ vét và quần yếm nữ - Bộ đồ cho gia đình', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ vét và quần yếm nữ - Quần yếm', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ vét và quần yếm nữ - Bộ', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Bộ vét và quần yếm nữ - Bộ vét', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo cánh & Áo sơ mi', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Bodysuit', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo hoodie & Áo len', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo khoác & Áo choàng', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Hàng dệt kim', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo Polo', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo thun', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo vest, Tank Top & Áo quây', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Áo nữ - Áo gilê', "fee": 0.1400},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Phụ kiện áo lót', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Áo lót không gọng', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Áo lót', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Đồ nội y', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Quần lót', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Đồ lót định hình', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Tất', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Đồ giữ ấm mặc bên trong', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Quần bó', "fee": 0.1500},
        {"category": 'Thời trang - Trang phục nữ & Đồ lót - Đồ lót nữ - Bộ đồ lót', "fee": 0.1500},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu tín dụng bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu dữ liệu bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Thẻ quà tặng bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu quà tặng bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu khách sạn bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu chụp ảnh bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu đại lý du lịch bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Phiếu quà tặng - Phiếu quà tặng bản cứng - Phiếu du lịch bản cứng', "fee": 0.1150},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Sách hoạt động', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Khoa học xã hội và nhân văn cho thiếu nhi', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Văn học & nghệ thuật thiếu nhi', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Khoa học và công nghệ cho thiếu nhi', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Sách giáo dục sớm & sách mềm', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Sách dành cho trẻ em & trẻ sơ sinh - Sách tranh', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Kinh tế & Quản lý - Kinh doanh & Quản lý', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Kinh tế & Quản lý - Kinh tế', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Kinh tế & Quản lý - Tài chính & Đầu tư', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Giáo dục & Trường học - Ngôn ngữ & Từ điển', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Giáo dục & Trường học - Sách tư vấn', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Giáo dục & Trường học - Sách giáo khoa', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Sự nghiệp & Tự lực', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Lịch sử & Văn hóa', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Nuôi dạy con cái & Gia đình', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Chính trị, Luật & Khoa học xã hội', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Tâm lý học & Mối quan hệ', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học xã hội và nhân văn - Tôn giáo & Triết học', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Truyện tranh & Manga', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Thủ công mỹ nghệ & Tự làm', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Thời trang & Làm đẹp', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Sức khỏe, Thể hình & Ăn kiêng', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Tử vi', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Giáo dục thai sản & tiền sản', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Công thức & Nấu nướng', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Thể thao & Thể hình', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Phong cách sống & Sở thích - Du lịch & Bản đồ', "fee": 0.1400},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Tiểu sử & Hồi ký', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Phim điện ảnh & Truyền hình', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Văn học', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Âm nhạc', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Viễn tưởng', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Vẽ tranh & Thiết kế', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Biểu diễn nghệ thuật', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Văn học & Nghệ thuật - Nhiếp ảnh & Video', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Tạp chí & Báo - Kinh doanh', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Tạp chí & Báo - Thời trang', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Tạp chí & Báo - Lối sống', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Tạp chí & Báo - Thiếu niên', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Nông lâm ngư nghiệp', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Kiến trúc', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Máy tính & Mạng', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Công nghệ công nghiệp', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Y khoa', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Khoa học & Công nghệ - Khoa học tự nhiên', "fee": 0.1350},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Video & nhạc - Băng cassette', "fee": 0.0850},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Video & nhạc - CD', "fee": 0.0850},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Video & nhạc - DVD', "fee": 0.0850},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Video & nhạc - VHS', "fee": 0.0850},
        {"category": 'Tạp hoá - Sách, tạp chí & âm thanh - Video & nhạc - Vinyl', "fee": 0.0850},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Vật tư dùng cho công việc kế toán', "fee": 0.1450},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Họa cụ', "fee": 0.1150},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Vật tư dùng trong văn phòng', "fee": 0.1450},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Lịch & Phụ kiện', "fee": 0.1150},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Thẻ', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Phụ kiện & Giá để đồ bàn học', "fee": 0.1150},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Phong bì & Đồ bưu điện', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Quà tặng & Giấy gói', "fee": 0.1000},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Phù hiệu & Đồ đi kèm', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Nhãn, Bìa phân trang & Tem', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Sổ tay & Giấy', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Dụng cụ cắt dùng trong văn phòng', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Sản phẩm giữ tài liệu văn phòng', "fee": 0.1150},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Dụng cụ đo dùng trong văn phòng', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Dụng cụ thuyết trình dùng trong văn phòng', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Đồ dùng học tập & giáo dục', "fee": 0.1150},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Băng dán, keo dán & chốt buộc', "fee": 0.1200},
        {"category": 'Tạp hoá - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Đồ để viết & sửa', "fee": 0.1150},
        {"category": 'Tạp hoá - Phụ kiện thời trang - Phục sức & phụ kiện - Móc khóa', "fee": 0.1450},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Bột làm bánh', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Hỗn hợp nướng bánh', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Bột nở & Baking soda', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Bánh mì vụn & nhân nhồi', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Bơ & Bơ thực vật', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Phô mai & Bột phô mai', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Sữa đặc', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Kem', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Bột kem', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Màu thực phẩm', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Cao & Hương vị thực phẩm', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Dụng cụ rắc đường, láng đường & trang trí bánh kem', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Nướng bánh - Kẹo xốp', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Bia', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Rượu trái cây', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Rượu mạnh & rượu tráng miệng', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Rượu trái cây & rượu theo mùa', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Đồ uống pha sẵn & chuẩn bị sẵn', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Sake, Soju & Umeshu', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Vang sủi & Sâm panh', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Rượu mạnh', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Bia, Rượu & Rượu mạnh - Rượu', "fee": 0.1350},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Đồ uống sô-cô-la & Sữa mạch nha', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Cà phê', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Sản phẩm thay thế cà phê', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Topping đồ uống', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Đồ uống có ga', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Hỗn hợp đồ uống dạng bột', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Nước ép & Sinh tố', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Thực phẩm dinh dưỡng & đồ uống protein', "fee": 0.1300},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Đồ uống không cồn', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Đồ uống thể thao & Nước tăng lực', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Sirô & nước cô đặc', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Trà', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Soda & nước có ga', "fee": 0.1300},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đô ̀uôńg - Nước & Nước có vị', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Lễ tế lễ - Gia Sú', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Bánh mỳ', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Bánh ngọt và bánh nướng', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Deli', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Trứng', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Thực phẩm đông lạnh', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Hoa quả', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Kem', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Bộ dụng cụ ăn uống', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Thịt', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Nấm', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Pasta & nước xốt', "fee": 0.1050},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Bánh ngọt', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Pizza & focaccia', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Món ăn chế biến sẵn', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Thịt & Hải sản đã chế biến', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Sandwich & món cuốn', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Hải sản', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Súp & hầm', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Đậu hũ', "fee": 0.1050},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Rau', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm tươi & đông lạnh - Thực phẩm thay thế thịt', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Sữa và bơ sữa - Sữa tươi', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Sữa và bơ sữa - Sữa thực vật', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Sữa và bơ sữa - Sữa bột', "fee": 0.1100},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Sữa và bơ sữa - Sữa UHT', "fee": 0.1100},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Sữa và bơ sữa - Sữa chua & sản phẩm làm từ sữa lên men', "fee": 0.1050},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Yến sào', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Ngũ cốc ăn sáng, Ngũ cốc & Yến mạch', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Thực phẩm đóng hộp, lọ & đóng gói', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Lẩu ăn liền', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Mì gói', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Cơm & Cháo ăn liền', "fee": 0.1300},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Thực phẩm ăn liền - Rau muối chua, dưa chua & Chutney', "fee": 0.1100},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Thanh bánh', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Bánh quy, Bánh cookies & Bánh xốp', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Kẹo', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Kẹo cao su nhai & Kẹo cao su thổi', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Sô-cô-la & đồ ăn nhẹ có sô-cô-la', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Khoai tây giòn & thức ăn nhanh có nhân', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Bánh pudding sữa trứng & thạch', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Đồ ăn nhẹ khô', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Bộ quà tặng', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Quả hạch & đậu', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Đồ ăn nhẹ gluten & gốc thực vật', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Bắp rang bơ', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Rong biển', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Hạt', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Đồ ăn vặt - Bánh ăn vặt và bánh bột nhào', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Đậu & Ngũ cốc', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Nước hầm xương, Nước thịt & Súp ăn liền', "fee": 0.1150},

        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Xốt nấu ăn', "fee": 0.1150},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Rượu nấu ăn', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Mứt, nước xốt & chất phết lên bánh', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Thực phẩm khô', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Chất điều vị', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Bột mì', "fee": 0.1200},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Thảo mộc, Gia vị & Hạt nêm', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Si-rô mật ong & phong', "fee": 0.1250},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Dầu', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Pasta, mì & bún', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Cơm', "fee": 0.0900},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Muối', "fee": 0.0900},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Đường & Chất tạo ngọt', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ ăn & Đồ uống - Kẹp & Đồ dùng nấu ăn cần thiết - Giấm', "fee": 0.0850},
        {"category": 'Tạp hoá - Đồ gia dụng - Đồ gia dụng - Đồ vệ sinh nhà cửa', "fee": 0.0900},
        {"category": 'Tạp hoá - Đồ gia dụng - Đồ gia dụng - Cuộn giấy & khăn lau nhà bếp', "fee": 0.0950},
        {"category": 'Tạp hoá - Đồ gia dụng - Đồ gia dụng - Khăn giấy & khăn ăn & khăn lau', "fee": 0.0900},
        {"category": 'Tạp hoá - Đồ gia dụng - Đồ gia dụng - Giấy vệ sinh & giấy lau', "fee": 0.0950},
        {"category": 'Tạp hoá - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Bột giặt', "fee": 0.0900},
        {"category": 'Tạp hoá - Đã qua sử dụng - Sách - Truyện Tranh Được Phân Loại', "fee": 0.1350},
        {"category": 'Tạp hoá - Đã qua sử dụng - Sách - Sách Chưa Phân Loại', "fee": 0.1350},
        {"category": 'Tạp hoá - Đã qua sử dụng - Sách - Sách Hiếm & Sưu Tầm', "fee": 0.1350},
        {"category": 'Tạp hoá - Sản phẩm trực tuyến - Viễn thông - Dữ liệu di động', "fee": 0.1150},
        {"category": 'Tạp hoá - Sản phẩm trực tuyến - Viễn thông - Nạp tiền di động', "fee": 0.1150},
        {"category": 'Tạp hoá - Sản phẩm trực tuyến - Thẻ giảm giá - Phiếu giảm giá và vận chuyển', "fee": 0.1150},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Sữa tắm & Xà phòng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Dầu xoa bóp & dầu dưỡng thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Bộ dụng cụ chăm sóc cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Mặt nạ cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Kem & Sữa dưỡng thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Tẩy tế bào chết & Lột da cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Kem định hình cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Kem chống nắng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Chăm sóc ngực', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Khử mùi', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Kem, wax và nước cạo râu', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Dụng cụ xoa bóp thủ công', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Chăm sóc cổ', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Phấn rôm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Dầu thuộc da & tự thuộc da', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Kính áp tròng màu', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Kính áp tròng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Bộ dụng cụ cho kính áp tròng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Dung dịch ngâm rửa kính áp tròng & Thuốc nhỏ mắt', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Thuốc nhỏ tai', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Nút tai', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Sản phẩm lấy ráy tai', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Kính đọc sách', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mắt & tai - Mặt nạ ngủ', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Kem bôi âm đạo', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Sản phẩm khử mùi vùng kín', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Dung dịch vệ sinh phụ nữ', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Bình xịt & kem mãn kinh', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Cốc nguyệt san', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Khăn vệ sinh', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho phụ nữ - Băng vệ sinh', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Nước hoa - Bộ nước hoa', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Nước hoa - Nước hoa nam', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Nước hoa - Nước hoa', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Nước hoa - Nước hoa unisex', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Nước hoa - Nước hoa nữ', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Bàn chải & lược chải tóc', "fee": 0.1600},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Thuốc nhuộm tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Sản phẩm chống rụng tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Điều trị tóc / điều trị da đầu', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Bột tạo kiểu tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Dụng cụ tạo kiểu không nhiệt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Keo bọt & Gel', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc & Tạo kiểu tóc - Dầu gội & Dầu xả', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc tay, chân & móng - Sản phẩm kiểm soát mùi hôi chân', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc tay, chân & móng - Sữa dường, kem & tẩy tế bào chết cho tay', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc tay, chân & móng - Mặt nạ tay & chân', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc tay, chân & móng - Chai khử trùng cầm tay', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc tay, chân & móng - Nước rửa tay', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Kem BB và Kem CC', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Phấn má', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Trang điểm cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Phấn tạo khối & Phấn bắt sáng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Kem che khuyết điểm & Phấn nền', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Tăm bông', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Chì & Gel kẻ lông mày', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Kẹp uốn mi', "fee": 0.1600},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Kẻ mắt & Kẻ viền môi', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Phấn mắt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Mí mắt giả & keo', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Kem dưỡng mi', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Son môi & Son bóng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Lớp nền trang điểm và Kem lót', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Mút trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Cọ trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Xịt cố định lớp trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Gương trang điểm', "fee": 0.1600},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Tẩy trang', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Bộ trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Dụng cụ trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Mascara', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Phấn', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Bông phấn', "fee": 0.1600},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Máy & bộ dụng cụ xăm hình', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Xóa hình xăm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Trang điểm - Hình xăm tạm thời', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Đồ tắm & Chăm sóc cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Chăm sóc tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Đồ trang điểm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Phụ kiện cạo thủ công', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Dao cạo', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Bọt cạo râu & Nước hoa sau khi cạo râu', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Bộ dụng cụ cạo', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Sản phẩm chăm sóc dành cho nam giới - Chăm sóc da', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Dụng cụ làm móng tay & chân', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Vẽ móng & Sơn móng tay', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Phụ kiện & đồ trang trí móng nghệ thuật', "fee": 0.1600},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Bộ dụng cụ sơn móng tay', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Nước tẩy sơn móng tay', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc móng tay - Điều trị móng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Chỉ & tăm nha khoa', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Chăm sóc răng miệng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Nước súc miệng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Vệ sinh mũi', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Bộ dụng cụ chăm sóc răng miệng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Xịt miệng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Phụ kiện chỉnh nha', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Làm trắng răng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Cây cạo lưỡi', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Bàn chải đánh răng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc mũi & răng miệng - Kem đánh răng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Phụ kiện', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Thiết bị Làm đẹp cơ thể', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Máy uốn & ép tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Dao cạo lông mày điện', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Dao cạo râu điện', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Bàn chải đánh răng điện', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Thiết bị làm đẹp da mặt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Máy sấy lông', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Máy tẩy lông', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Máy xén & Tông đơ cắt tóc', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Thiết bị massage', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Dụng cụ tỉa lông mũi & tai', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Máy tăm nước', "fee": 0.0950},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Sản phẩm đặc trị mụn', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Sản phẩm đặc trị mắt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Mặt nạ', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Tẩy tế bào chết & Lột da mặt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Sữa rửa mặt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Kem massage mặt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Kem chống nắng cho da mặt', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Sản phẩm đặc trị môi', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Kem dưỡng ẩm & Xịt thơm', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Sản phẩm đặc trị mũi', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Serum & Tinh chất', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Bộ dụng cụ chăm sóc da', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Dụng cụ chăm sóc da', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc da - Toner', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc cá nhân đặc biệt - Tã người lớn', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc cá nhân đặc biệt - Vá nhiệt', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc cá nhân đặc biệt - Túi chườm nước đá', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc cá nhân đặc biệt - Tấm lót giường thấm nước tiểu', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Chăm sóc cá nhân đặc biệt - Thuốc đuổi côn trùng', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Phương pháp điều trị thay thế - Châm cứu', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Phương pháp điều trị thay thế - Liệu pháp thay thế', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Phương pháp điều trị thay thế - Tinh dầu trị liệu bằng hương thơm', "fee": 0.1450},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Phương pháp điều trị thay thế - Thảo dược', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Cân trong nhà tắm', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Niềng răng & Hỗ trợ', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Chất diệt khuẩn', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Electric Stimulators', "fee": 0.1500},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Que thử kế hoạch hóa gia đình', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Vậtt dụng sơ cứu', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Kiểm tra & Theo dõi Sức khỏe', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Trợ thính', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Dụng cụ phòng thí nghiệm', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Khẩu trang y tế', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Thuốc hỗ trợ', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Mặt nạ bảo hộ PPE', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Thiết bị & phụ kiện hỗ trợ hô hấp', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Ngủ & ngáy', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Cai thuốc lá', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Nhiệt kế', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Gậy chống', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Vật tư y tế - Xe lăn', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thực phẩm bổ sung - Thực phẩm chăm sóc sắc đẹp', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thực phẩm bổ sung - Thực phẩm bổ sung thể hình', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thực phẩm bổ sung - Thực phẩm bổ sung sức khỏe', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thực phẩm bổ sung - Quản lý cân nặng', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Dị ứng, Xoang & Hen suyễn', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Thuốc chống nấm', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Y học Trẻ nhỏ & Trẻ em', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Ho & Cảm lạnh', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Vết cắt & vết thương', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Tiêu hóa & Buồn nôn', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Chăm sóc Bệnh chàm, Bệnh vẩy nến và bệnh Rosacea', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Giảm đau', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Thuốc & Điều trị không kê đơn - Vết sẹo & vết rạn da', "fee": 0.1400},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Sức khỏe tình dục - Bao cao su', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Sức khỏe tình dục - Chất bôi trơn', "fee": 0.1550},
        {"category": 'Sức khoẻ, Làm đẹp & Chăm sóc cá nhân - Sức khỏe - Sức khỏe tình dục - Chất tăng cường hiệu suất', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Pin & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Vòng bi & vòng đệm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Đai, ống mềm & puli', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Thân, khung & cản trước', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Hệ thống phanh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Hệ thống truyền động, hộp số & khớp ly hợp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Bộ phận động cơ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Khói & khí thải', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Hệ thống nhiên liệu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Đánh lửa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Bộ tản nhiệt, làm mát động cơ & điều hòa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Chống va đập, thanh giằng và nhíp xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Lốp & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Bánh xe, vành bánh xe & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Bộ phận thay thế cho ô tô - Cần gạt nước & rửa kính', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Hệ thống báo động & An ninh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Âm thanh trên ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Camera hành trình', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Thiết bị điện trên ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Trình phát video trên ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Phụ kiện điện tử', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Bộ phát FM & Bluetooth', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - GPS & Phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Hệ thống thông minh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Bộ sạc USB', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Thiết bị điện tử trên ô tô - Video giám sát', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Đồ trang trí đầu ăng-ten', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Mái che & tấm che cho ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Kệ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Dán xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Cái kẹp biên lai thuế đường trên xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Viền crôm & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Đồ trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Kèn & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Tấm chắn bùn & chắn nước bắn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Biển số', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Dải phản quang', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Bộ dụng cụ gấp gương bên', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Tấm chắn gió & che nắng cửa xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Tấm che nắng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Phim cửa sổ & Che nắng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên ngoài ô tô - Kính chống chói', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Thảm chống trượt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Nước hoa ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Hộp đựng chìa khóa ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Thảm ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Đồ trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Dụng cụ thoát hiểm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Chốt & Kẹp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Cấu kiện bên trong', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Dán bên trong ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Khung đỡ & Giá đỡ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Gối cổ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Bàn đạp & cần số', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Giá đỡ & Phụ kiện phía sau', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Đệm ngồi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Khóa & thiết bị an ninh vô lăng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Bọc vô lăng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện bên trong ô tô - Hộc đựng đồ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Khung gầm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Vỏ bọc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn sương mù', "fee": 0.1450},
        {"category":
            'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn pha ô tô (Halogen)', "fee": 0.1450},
        {"category":
            'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn pha ô tô (LED)', "fee": 0.1450},
        {"category":
            'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn pha ô tô (Xenon)', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn báo', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Đèn Light Bar & Đèn làm việc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Đèn xe - Dây điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Dụng cụ tháo lắp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Dụng cụ sửa chữa ắc quy ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Dụng cụ sửa chữa thân xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Công cụ kiểm tra ô tô', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Trình đọc & Trình quét mã', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Công cụ chẩn đoán', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Công cụ sửa chữa động cơ & Hộp số', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Công cụ kim loại tấm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Dụng cụ sửa chữa ô tô - Công cụ sửa chữa & Lắp lốp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Phụ kiện rửa xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Máy rửa xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Dung dịch vệ sinh & bảo dưỡng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Bảo dưỡng động cơ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Bảo dưỡng nội thất', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Dầu', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Sơn & Dụng cụ sửa chữa cửa sổ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Bảo dưỡng sơn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Máy đánh bóng & Phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Súng phun nước & Bình phun bọt tuyết', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Rửa & Bảo dưỡng ô tô - Sửa chữa cửa sổ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Hộp & thùng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Thảm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Tay lái & tay nắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Mũ bảo hiểm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Áo khoác & áo mưa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Khóa & an ninh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Phụ kiện xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Trang phục và mũ trùm đầu đi xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Nhãn dán & phim cho xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Tấm chắn bùn & chắn nước bắn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Đồ bảo hộ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Phụ kiện xe máy - Ghế & áo ghế', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Pin & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Hệ thống phanh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Cáp & ống', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Hệ thống truyền động, hộp số & khớp ly hợp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Khói & khí thải', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Khung & Phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Kèn & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Đèn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Gương & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Chất chống đông và chất bôi trơn cho xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Bộ lọc cho xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Dầu xe máy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Chống va đập, thanh giằng và nhíp xe', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Bu-gi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Lốp & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Linh kiện mô tô - Bánh xe, vành bánh xe & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe máy - Xe máy hộp số tự động', "fee": 0.0150},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe máy - Xe máy điện', "fee": 0.0150},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe máy - Xe máy hộp số chủ động', "fee": 0.0150},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng & Phụ kiện thuyền', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng xe điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng xe tải', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Bộ phận & Phụ kiện xe lưu động', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng & Phụ kiện xe đạp Quad', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng xe cứu hộ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Phụ tùng xe trượt tuyết', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Vận chuyển & Bảo quản', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Ô tô & xe máy - Xe Quads, Xe lưu động & Thuyền - Bộ phận & phụ kiện tàu thủy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Đồ tắm & Chăm sóc cơ thể - Phụ kiện nhà tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Chăm sóc sắc đẹp & Chăm sóc cá nhân - Thiết bị chăm sóc cá nhân - Ghế mát-xa', "fee": 0.0950},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Tiền & tiền xu sưu tầm - Tiền giấy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Tiền & tiền xu sưu tầm - Tiền xu & vàng thỏi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Tranh phương Tây', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Thư pháp Trung Quốc', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Lư hương & nhang', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Kiến diêu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Tranh Trung Quốc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Đồ gốm màu đỏ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Đồ gốm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Đá quý & điêu khắc đá', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập văn hóa đương đại - Khắc dấu', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Hộp mù', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Bản ghi CD, DVD & Vinyl', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Tượng nhỏ & tượng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Ô tô mô hình & Đồ chơi Diecast', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Nhãn Dán Không Thể Thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Thẻ ảnh', "fee": 0.1600},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Đĩa', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Thú Nhồi Bông', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Tem bưu chính', "fee": 0.1000},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Giải trí - Ảnh in & Áp phích', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Bóng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Sách', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Tượng nhỏ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Cờ & Biểu ngữ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Găng tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Câu lạc bộ golf', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Mũ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Áo thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Ảnh chụp', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Ảnh in & Áp phích', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Tạp chí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Giày', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Nhãn Dán Thể Thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Bộ sưu tập thể thao - Cúp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Khung giường & đầu giường - thẻ trao đổi Không Thể Thao Đã Mở Trực Tiếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Khung giường & đầu giường - thẻ trao đổi Thể Thao Đã Mở Trực Tiếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Khung giường & đầu giường - Thẻ bài phi thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Khung giường & đầu giường - Thẻ bài thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Bộ sưu tập - Khung giường & đầu giường - Phụ kiện thẻ bài', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Máy tính & Thiết bị Văn phòng - Văn phòng phẩm & Vật tư - Két sắt', "fee": 0.1150},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Giường', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Bàn đầu giường', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Tủ', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Ghế tựa', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Bộ nội thất', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Đệm', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Kệ & Giá đỡ', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Sofa', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Ghế đẩu & Ghế dài', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Bàn & Bàn làm việc', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trẻ em - Tủ quần áo', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất thương mại - Nội thất khách sạn', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất thương mại - Nội thất văn phòng', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất thương mại - Nội thất nhà hàng', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất thương mại - Nội thất salon', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất thương mại - Nội thất trường học', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất gia đình - Phụ tùng nội thất', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Thẻ bài & phụ kiện', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Giường', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Ghế tựa', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Cây treo đồ', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Tủ', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Bàn ghế chơi game', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Bộ nội thất trong nhà', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Bàn trang điểm', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Đệm', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Vách ngăn phòng', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Kệ & Giá đỡ', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Sofa', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Ghế đẩu & Ghế dài', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Bàn & Bàn làm việc', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Giá đỡ TV & Bàn đầu giường', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất trong nhà - Tủ quần áo', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Ghế tựa ngoài trời', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Bộ nội thất ngoài trời', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Kệ ngoài trời', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Sofa ngoài trời', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Bàn ngoài trời', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Xích đu ở sân trong', "fee": 0.1320},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Ô ở sân trong', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Đồ nội thất - Nội thất ngoài trời - Ghế đẩu & Ghế dài', "fee": 0.1270},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Phụ kiện đồ đạc nhà tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Bộ đồ đạc nhà tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Gương nhà tắm', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Thanh vịn & Ghế an toàn trong phòng tắm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Bồn rửa nhà tắm', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Vòi nước nhà tắm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Bồn tắm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Vòi xịt & các bộ phận vòi xịt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Móc & Thanh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Thiết bị tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà tắm - Toilet & các bộ phận toilet', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Cửa ra vào, Cổng & Cửa sổ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Sưởi ấm, Làm mát & Thông gió', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Thang', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Vật tư & dụng cụ sơn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Mái & Sàn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Xe đẩy', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Sơn tường', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Giấy dán & đồ trang trí tường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật tư xây dựng - Dụng cụ dán giấy dán tường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Đầu nối & Thiết bị đầu cuối', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Ổ cắm & Phụ kiện điện', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Động cơ, máy phát điện & phụ kiện', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Thiết bị tiết kiệm điện', "fee": 0.1100},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Bộ nguồn', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Rơ le & Cầu dao', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Công tắc & Phụ kiện', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Bộ biến áp', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ dùng & thiết bị điện - Dây & Cáp', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Vật dụng nuôi ong', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Hạt giống cây trồng & hoa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Hoa tươi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Nhà vườn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Trang trí sân vườn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Bình & Chậu trong vườn', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Đất trồng và Phân bón', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Nhà kính & khay ươm hạt giống', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Cây cảnh', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Máy sưởi hiên & bếp sưởi', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Kiểm soát sâu bệnh', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Giàn & công cụ chăm sóc cây trồng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Hồ bơi, bể tắm nước nóng & vật tư', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Vườn giường', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Vật dụng làm vườn - Tưới nước & Tưới tiêu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Tủ bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Phụ kiện đồ đạc nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Bộ đồ đạc nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Bồn rửa nhà bếp', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Vòi nước nhà bếp', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đồ đạc nhà bếp - Thiết bị lọc nước', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Bóng đèn, đèn tuýp & dải đèn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn thương mại', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn trong nhà', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Phụ kiện đèn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn trang trí', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn ngoài trời', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn di động', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Đèn & hệ thống chiếu sáng - Đèn chuyên nghiệp', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - An ninh & An toàn - Chuông cửa & Hệ thống liên lạc nội bộ', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - An ninh & An toàn - Bộ dụng cụ khẩn cấp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - An ninh & An toàn - Báo động an ninh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - An ninh & An toàn - Thiết bị an toàn lao động', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Hệ thống nhà thông minh - Hệ thống điều khiển rèm cửa tự động', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Hệ thống nhà thông minh - Điều khiển nhà thông minh', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Hệ thống nhà thông minh - Cảm biến chuyển động thông minh', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Hệ thống nhà thông minh - Hệ thống điều khiển nhiệt độ', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Năng lượng mặt trời & gió - Bộ điều khiển & phụ kiện sạc', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Năng lượng mặt trời & gió - Bộ biến tần điện', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Năng lượng mặt trời & gió - Pin mặt trời', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Năng lượng mặt trời & gió - Hệ thống năng lượng mặt trời', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Sửa chữa nhà cửa - Năng lượng mặt trời & gió - Tua bin gió', "fee": 0.1050},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Thảm phòng tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Đồ trong phòng tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Bộ phòng tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Cốc để nhà tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Mũ tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Rèm & Thanh treo rèm tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Khay đựng xà phòng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Máy lấy xà phòng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Bàn chải vệ sinh & cây thông bồn cầu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Đệm ngồi bồn cầu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Hộp để bàn chải đánh răng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Khăn tắm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng phòng tắm - Bồn tắm & Bồn ngâm chân', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Phông nền & Biểu ngữ', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Bóng bay', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Đồ trang trí bánh', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Bộ đồ ăn dùng một lần', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Đồ trang trí lễ hội', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Diêm', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Túi & Quà tặng dự tiệc', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Nón tiệc, mặt nạ & phụ kiện', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Đèn Khổng Minh', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Bình xịt, kim tuyến & băng giấy màu', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ dùng cho lễ hội & bữa tiệc - Đồ dùng đám cưới', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Tạp dề', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Thùng rác', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Chổi', "fee": 0.0850},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Xô', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Khăn lau', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Găng tay vệ sinh', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Bọc giày dùng một lần', "fee": 0.0850},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Chắn bụi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Máy hút bụi/Đầu máy hút bụi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Chất tẩy rửa formaldehyde', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Nước hoa để phòng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Cây lau nhà', "fee": 0.0850},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Tấm chống ẩm, nấm mốc & nhậy', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Thuốc diệt cỏ & Kiểm soát sâu bệnh', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Tấm chắn nước bắn', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Bọt biển & miếng cọ rửa', "fee": 0.0850},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Chổi cao su', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng - Túi rác', "fee": 0.0850},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Khay giữ nến', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Nến', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Bìa mô hình', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Đồng hồ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Hoa, cây & trái cây trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Sơn trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Hình dán trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Đồ trang trí phong thủy', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Quạt tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Đồ treo trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Móc & Giá', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Gương', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Hộp nhạc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Album ảnh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Khung ảnh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Lợn đất', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Tấm & Biển hiệu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Áp phích & tài liệu in', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Nam châm tủ lạnh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Đồ trang trí theo tôn giáo', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Tượng & Tượng nhỏ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Thảm trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Trang trí nội thất - Bình hoa & đồ lót bình', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Móc treo & Kẹp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Móc & Giá xoay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Túi', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Giỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Chai & Lọ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Hộp & Thùng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ đựng trong nhà - Hộp để & Giá', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Giá phơi đồ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Bàn ủi', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Bóng & Đĩa giặt', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Ván giặt', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Túi giặt', "fee": 0.0950},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Dụng cụ & phụ kiện giặt là - Dây phơi', "fee": 0.0900},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Túi chườm nóng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Phụ kiện bật lửa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Quần áo đi mưa', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Ủng cao su chống nước', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Áo mưa', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ gia dụng - Đồ gia dụng khác - Ô dù', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Bộ dụng cụ làm bánh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Khay & Khuôn nướng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Khay nướng bánh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Dụng cụ làm bánh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Dụng cụ trang trí', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ làm bánh - Găng tay bắc bếp', "fee": 0.1400},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng quầy rượu & Đồ uống rượu - Bộ đồ dùng ở quầy rượu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng quầy rượu & Đồ uống rượu - Đồ dùng quầy rượu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng quầy rượu & Đồ uống rượu - Thiết bị làm rượu vang', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng quầy rượu & Đồ uống rượu - Giá để rượu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Tiệc nướng barbecue - Đồ dùng nướng thịt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Tiệc nướng barbecue - Vỉ nướng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Phụ kiện dụng cụ nấu nướng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Bộ dụng cụ nấu ăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Đồ nấu ăn dùng một lần', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Xoong & Chảo', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Nồi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Nồi áp suất', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ nấu ăn - Nồi hấp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Bát', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Đũa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Dĩa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Dao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Hộp đựng cơm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Khăn ăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Miếng lót & Đế lót', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Đĩa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Thìa', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Đế đỡ bộ đồ ăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao kéo & Bộ đồ ăn - Bộ đồ ăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Chén & Đĩa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Phụ kiện bộ đồ uống', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Cốc thủy tinh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Chai rượu để trong túi bên hông', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Ấm & Bình', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Cốc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Phích', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Bộ đồ uống - Bình nước', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Thớt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Dao nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Kéo nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Bộ hộp đựng dao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Hộp để dao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Dao nhà bếp - Dụng cụ mài dao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ nấu ăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ chế biến đồ uống', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ chế biến các món trứng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Cái đánh lửa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Đồ đựng rau củ quả', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ làm kem', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Cân nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Nhiệt kế nhà bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Đồng hồ hẹn giờ trong bếp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ đo lường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ chế biến thịt & thịt gia cầm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Máy lấy dầu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ mở', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ làm pasta & pizza', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ nạo & Dụng cụ cắt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Thùng bảo quản', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Dụng cụ chế biến hải sản', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Đồ đựng gia vị', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Sàng và Chao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ dùng & Dụng cụ nhà bếp - Khác', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Túi lọc cà phê', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Bình cà phê', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Bộ phin pha cà phê', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Dụng cụ pha cà phê', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Máy xay cà phê bằng tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Bình sữa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Bộ thưởng trà', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Dụng cụ pha trà', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng nhà bếp - Đồ để uống trà & cà phê - Ấm trà', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Thức ăn cho chim', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Chăm sóc chim', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Đồ chơi', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Lồng & Phụ kiện', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Dụng cụ cho ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Dụng cụ chải lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Xích đu & Cành để đậu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho chim - Dụng cụ hỗ trợ đào tạo', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Camera & Màn hình', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Túi & dụng cụ vận chuyển', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Đồ chơi cho mèo', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Vòng cổ, Đai ngực & Dây dắt', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Đồ chơi cho chó', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Đồ cho ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Vật kỷ niệm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Phụ kiện cho chó & mèo - Đào tạo & Hỗ trợ Hành vi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Bốt & Đồ bảo vệ móng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Áo choàng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Trang phục', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Váy', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Kính mắt', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Phụ kiện cài đầu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Mũ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Áo phao', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Phụ kiện cổ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Áo mưa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Áo sơ mi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Quần áo cho chó & mèo - Áo len & Áo hoodie', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Thức ăn cho chó & mèo - Thức ăn cho mèo', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Thức ăn cho chó & mèo - Món ăn cho mèo', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Thức ăn cho chó & mèo - Thức ăn cho chó', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Thức ăn cho chó & mèo - Món ăn cho chó', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Giường, Sofa & Thảm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Lồng & Giỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Cửa cho mèo & chó', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Võng cho mèo', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Chuồng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Rào chắn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Cột & Bảng cào móng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Nội thất cho chó & mèo - Cầu thang & Cầu nâng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Phụ kiện tắm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Chăm sóc móng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Lược & Bàn chải', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Xịt khử mùi & nước hoa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Chăm sóc tai', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Chăm sóc mắt', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Tông đơ cắt tỉa lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Kéo cắt tỉa lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Khăn lau', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Máy sấy lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Sản phẩm tẩy lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Chăm sóc răng miệng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Dầu gội & Dầu xả', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Đồ chải chuốt cho chó & mèo - Gel & Bột tạo kiểu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Chăm sóc sức khỏe cho chó & mèo - Sản phẩm đặc trị bọ chét & bọ ve', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Chăm sóc sức khỏe cho chó & mèo - Thuốc', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Chăm sóc sức khỏe cho chó & mèo - Vòng chụp cổ & hỗ trợ cho thú cứng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Chăm sóc sức khỏe cho chó & mèo - Vitamin & Thực phẩm bổ sung', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Tã, Miếng lót & Khay', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Khay & Hộp đựng cát vệ sinh', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Xịt khử mùi & tẩy vết bẩn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Túi đựng phân & Xẻng xúc', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Hệ thống huấn luyện vệ sinh cho thú cưng', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Cát vệ sinh cho chó & mèo - Máy dò nước tiểu', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Lồng & Phụ kiện', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Giá đỡ & dây', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Khuyên tai gia súc', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Đồ dùng chăm sóc sức khỏe cho gia cầm', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Dụng cụ cho ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Thức ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Dụng cụ chải lông', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư cho gia cầm & gia súc - Đồ chơi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Thuốc cho cá cảnh', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Thức ăn cho vật nuôi trong bể cá', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Bể cá & Bể chứa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Công cụ làm sạch', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Đồ trang trí', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Dụng cụ cho ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Đèn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Thực phẩm chức năng & Chăm sóc sức khỏe', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Bơm & Bộ lọc', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Kiểm soát nhiệt độ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho cá & loài sống dưới nước - Xử lý nước', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Công cụ làm sạch', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Đồ trang trí', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Dụng cụ cho ăn', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Đèn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Thức ăn cho bò sát', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Đồ dùng chăm sóc sức khỏe cho loài bò sát', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Điều khiển nhiệt độ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho bò sát & động vật lưỡng cư - Nhà kiếng & vật tư vận chuyển', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Lồng vận chuyển', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Vòng cổ, Đai ngực & Dây dắt', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Bánh xe chạy', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Đồ cho ăn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Dụng cụ chải lông', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Vật tư về sức khỏe', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Chuồng & Môi trường sống', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Xịt khử mùi & tẩy vết bẩn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Quần áo cho thú cưng nhỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Thức ăn cho thú cưng nhỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng cho thú cưng - Vật tư dành cho động vật nhỏ - Đồ chơi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Pin cúc áo', "fee": 0.0950},
        {"category": 'Nhà cửa & Đời sống - Điện thoại & Đồ điện tử - Phụ kiện đa năng - Pin khô', "fee": 0.1000},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Mở hộp thẻ trao đổi không thuộc lĩnh vực thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Gói & Hộp thẻ trao đổi Không Thể Thao', "fee": 0.1450},
        {"category":
            'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - thẻ trao đổi không thuộc lĩnh vực thể thao (thẻ đơn) được phân loại', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - thẻ trao đổi Không Thể Thao - Thẻ Đơn Chưa Phân Loại', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Mở hộp thẻ trao đổi thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Thẻ trao đổi thể thao đơn lẻ được phân loại', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Gói & hộp thẻ trao đổi thể thao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - thẻ trao đổi Thể Thao - Thẻ Đơn Chưa Phân Loại', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Thẻ trao đổi sưu tầm - Phụ kiện thẻ trao đổi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đã qua sử dụng - Phụ kiện thể thao - Phụ Kiện Xe Đạp', "fee": 0.1200},
        {"category": 'Nhà cửa & Đời sống - Thể thao & Ngoài trời - Thiết bị cắm trại & đi bộ đường dài - Quạt cắm trại', "fee": 0.1200},
        {"category": 'Nhà cửa & Đời sống - Thể thao & Ngoài trời - Thiết bị giải trí ngoài trời & thư giãn - Đạp xe', "fee": 0.1200},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Váy giường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Phụ kiện giường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Bộ chăn ga gối đệm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Khăn trải giường', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Chăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Bộ chăn ga gối đệm cho trẻ em', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Thảm & miếng đệm làm mát', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Vỏ chăn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Chăn lông vịt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Tấm đệm & Nệm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Màn chống muỗi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Gối nằm & gối tựa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Mền', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Chăn ga gối đệm - Khăn trải giường & Vỏ gối', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Kim', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Phụ kiện may vá & Kim chỉ', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Bộ dụng cụ may thủ công', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Máy may', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Bộ dụng cụ may vá', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Dệt & Vải', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Vải & Đồ may - Chỉ', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Thảm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Bọc ghế', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Rèm cửa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Gối đệm, nệm & áo gối', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Khăn trải bàn & Thảm trang trí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Hàng dệt & Đồ nội thất mềm - Hàng dệt gia dụng - Bọc ghế sofa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Cưa xích', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Chĩa & Xẻng', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Dụng cụ dọn vườn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Găng tay làm vườn & trang bị bảo hộ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Phụ kiện dụng cụ làm vườn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Máy xén cỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Cuốc & Cào', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Máy cắt cỏ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Máy thổi lá & Máy hút bụi', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Máy dò kim loại', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Dụng cụ cắt tỉa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Dụng cụ cạo tuyết', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Dao & Xẻng', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ làm vườn - Dụng cụ làm vườn chuyên môn', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Rìu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Đục', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dụng cụ cắt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Búa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Máy tán đinh cầm tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Phụ kiện dụng cụ cầm tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Cân công nghiệp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Nhíp công nghiệp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dao', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dụng cụ xây dựng và ốp lát', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dụng cụ đa năng & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Kìm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Cưa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Kéo', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Tua vít', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dụng cụ cầm tay chuyên môn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Bộ dụng cụ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Dụng cụ sửa chữa đồng hồ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ cầm tay - Cờ lê', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Sản phẩm mài & hoàn thiện', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Chất kết dính, Băng dính & Chất hàn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Kẹp', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Phần cứng cửa', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Chốt & Móc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Phần cứng nội thất', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Nam châm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Phần cứng cơ khí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Ổ khóa & chốt khóa', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Dây thừng, Dây xích & Móc ròng rọc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Phần cứng - Phần cứng cửa sổ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ đo bằng điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ đo cầm tay', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ quang học', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ đo lường vật lý', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ đo áp suất', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ đo lường - Dụng cụ đo nhiệt độ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy nén khí', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy mài góc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy thổi', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy khoan điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Cưa điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Tua vít điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Cờ lê điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Súng bắn keo', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Súng nhiệt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Súng bắn đinh', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy đánh bóng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Phụ kiện dụng cụ điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Bộ dụng cụ điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy rửa áp lực', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Dụng cụ điện chuyên môn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Súng phun', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Dụng cụ điện - Máy phay gỗ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Máy bơm & Hệ thống đường ống - Ống & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Máy bơm & Hệ thống đường ống - Máy bơm, bộ phận & phụ kiện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Máy bơm & Hệ thống đường ống - Van & bộ phận', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Thiết bị hàn - Mỏ hàn điện', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Thiết bị hàn - Trạm hàn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Thiết bị hàn - Máy hàn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Thiết bị hàn - Phụ kiện hàn', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Bộ sắp xếp dụng cụ - Túi đựng dụng cụ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Bộ sắp xếp dụng cụ - Bọc & Hộp dụng cụ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Công cụ & Phần cứng - Bộ sắp xếp dụng cụ - Giá đỡ & Thanh treo dụng cụ', "fee": 0.1250},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Làm huy hiệu', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Làm cườm & trang sức', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Làm nến & xà phòng', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Đồ vẽ tự làm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Đồ gỗ tự làm', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Thủ công mỹ nghệ vải nỉ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Đan & móc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Thủ công da', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Gia công kim', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Gốm & Gốm sứ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Làm album thủ công & In dập', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - DIY - Đồ tự chế đặc biệt', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Máy bay & Trực thăng', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Động vật', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Thuyền & Tàu ngầm', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Ô tô, Xe buýt & Xe lửa', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Thảm nhảy', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Camera kỹ thuật số', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Phụ kiện đồ chơi điện', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Thú cưng điện tử', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Máy hát karaoke', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Xe máy', "fee": 0.1350},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Rô bốt', "fee": 0.1300},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Xe tăng', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Đồ chơi điện & điều khiển từ xa - Bộ đàm', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Trò chơi trong nhà', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Trò chơi thẻ bài', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Xúc xắc', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Trò chơi trên sàn nhà', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Thiết bị nhào lộn ma thuật', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Hình khối ma thuật', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Ghép hình', "fee": 0.1500},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Trò chơi & Ghép hình - Trò chơi xếp chồng', "fee": 0.1550},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Đàn synthesizer điện tử', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Đàn guitar & bộ dây', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Túi & Hộp đựng dụng cụ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Bàn phím & Piano', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Phụ kiện âm nhạc', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Nhạc cụ gõ', "fee": 0.1450},
        {"category": 'Nhà cửa & Đời sống - Đồ chơi & sở thích - Nhạc cụ & Phụ kiện - Nhạc cụ thổi', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Đồ dùng tắm cho trẻ', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Chậu tắm & Ghế tắm cho trẻ', "fee": 0.1250},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Máy tiệt trùng quần áo trẻ em', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Tã lót', "fee": 0.1100},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Dụng cụ cắt tỉa tóc cho trẻ', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Máy sấy tóc cho trẻ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Máy cắt tóc cho trẻ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Nước rửa tay', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Chăm sóc da cho trẻ', "fee": 0.0900},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Vitamin & Thực phẩm bổ sung cho trẻ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Chăm sóc mũi & răng miệng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Nước hoa', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Chăm sóc tóc & Tắm gội toàn thân', "fee": 0.0900},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Dụng cụ tạo hình tay & dấu chân', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Thiết bị đo chiều cao & chu vi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Thuốc diệt côn trùng & sâu bọ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Bột giặt', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Khay đựng thuốc', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Ty ngậm giảm đau khi mọc răng', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Cân', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Khăn tắm & Mũ tắm', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Chăm sóc bé & sức khỏe - Khăn lau & khay', "fee": 0.1250},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Quần bloomer, tã lót & đồ lót', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Bộ đồ liền thân & Áo liền quần', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Quần', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Trang phục', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Váy', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Bộ quà tặng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Áo hoodie & hoạt động', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Áo khoác & Áo choàng', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Giày', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Đồ ngủ', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Tất & Quần tất', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Áo len', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Đồ bơi', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Quần áo & Giày trẻ em - Áo', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Túi xách trẻ em', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Phục sức cho bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Bịt tai cho bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Khẩu trang cho bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Găng tay em bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Phụ kiện tóc cho bé', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Mũ & Mũ lưỡi trai em bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Khăn quàng cổ cho bé', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Yếm dãi & khăn ợ hơi', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Bộ quà tặng', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Phụ kiện thời trang cho em bé - Kính râm', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Ghế trẻ em', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Bàn trẻ em', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Xe tập đi cho bé', "fee": 0.1250},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Xích đu nhún cho bé', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Bàn thay tã', "fee": 0.1050},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Cũi & Giường', "fee": 0.1200},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Đệm & Bộ chăn ga gối đệm', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Nội thất cho trẻ em - Ghế tiểu tiện & dạy trẻ đi vệ sinh', "fee": 0.1150},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Tấm chắn & rào giường', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Bảo vệ cạnh & góc', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Bảo vệ chống điện giật', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Cổng & Ô cửa', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Thiết bị giám sát', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Màn chống muỗi', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - An toàn cho bé - Khóa & Dây đai an toàn', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi điện & điều khiển từ xa cho bé', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ hàng cho bé', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi âm thanh cho em bé', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi thể thao & ngoài trời cho em bé', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Bóng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi khi tắm', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Ghế ô tô & đồ chơi xe đẩy', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Búp bê & Gấu bông', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi trí tuệ & giáo dục sớm', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Bộ quà tặng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Máy leo núi trong nhà & thiết bị sân chơi trẻ em', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Gương', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Thảm nằm chơi an toàn', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Rào chắn', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Ngựa & Động vật bập bênh', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Đồ chơi con lật đật Roly-Poly', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Đồ chơi trẻ em - Mô hình nhân vật và người mẫu đồ chơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Ghế ngồi xe hơi cho trẻ em', "fee": 0.1250},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Địu', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Phụ kiện ghế ngồi xe hơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Dây đai dành cho trẻ em', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Túi tã', "fee": 0.1100},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Dây an toàn & phụ kiện', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Phụ kiện xe đẩy', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Những vật dụng cần thiết khi cho bé đi du lịch - Xe đẩy', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Đồ uống', "fee": 0.1000},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Sữa công thức tăng trưởng', "fee": 0.1000},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Sữa công thức sơ sinh', "fee": 0.0950},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Cháo, Bột & Ngũ cốc', "fee": 0.0950},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Món Ăn Chế Biến Sẵn & Món Ăn Kèm', "fee": 0.0950},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Sữa công thức & Thực phẩm cho trẻ - Đồ ăn vặt', "fee": 0.0950},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Quần áo & Phụ kiện thai sản', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Gối cho mẹ', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Dây an toàn cho thai phụ & phụ kiện', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Chăm sóc da cho mẹ', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Đồ lót cho mẹ', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Vitamin & Thực phẩm bổ sung cho mẹ', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Sữa công thức cho phụ nữ mang thai & cho con bú', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Quần áo cho bé bú', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Thiết bị theo dõi trước khi sinh', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Vật tư cho mẹ - Đai hỗ trợ', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Hộp đựng bình sữa & giá phơi', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Que rửa bình sữa cho bé', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Máy giữ ấm & máy làm nguội & khử trùng bình sữa', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Bình sữa & phụ kiện cho bé', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Đồ dùng trẻ em', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Miếng lót thấm sữa', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Máy hút sữa & phụ kiện', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Gối cho con bú', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Đầu vú cao su', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Máy xay chế biến thực phẩm', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Công thức & Tổ chức & Bảo quản sữa', "fee": 0.0950},
        {"category": 'Mẹ & Bé - Trẻ sơ sinh & thai sản - Cho bú & Cho ăn - Khăn che bé bú', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Quần', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Áo choàng & Áo khoác', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Trang phục & Phụ kiện', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Đồng phục đi học', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Đồ ngủ', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Tất', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Bộ vét & Bộ', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Áo', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé trai - Đồ lót', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Bốt', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Giày đế bằng', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Giày đi dự tiệc', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Dép xăng đan & Dép tông', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Dép lê', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé trai - Giày thể thao', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Quần', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Áo choàng & Áo khoác', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Trang phục & Phụ kiện', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Váy', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Đồng phục đi học', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Chân váy', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Đồ ngủ', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Tất', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Bộ vét & Bộ', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Quần bó', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Áo', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Quần áo bé gái - Đồ lót', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé gái - Bốt', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé gái - Giày đế bằng', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé gái - Dép xăng đan & Dép tông', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé gái - Dép lê', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Giày dép bé gái - Giày thể thao', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Khung giường & đầu giường - Quần Áo Bé Trai Nam Á', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Khung giường & đầu giường - Quần Áo Bé Gái Nam Á', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Túi xách & Hành lý', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Thắt lưng', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Chụp tai', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Kính mắt', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Mặt nạ', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Găng tay', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Phụ kiện cài đầu', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Phục sức & phụ kiện trẻ em', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Mũ trẻ em', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Khăn quàng cổ & Khăn choàng trẻ em', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Cà vạt & Nơ cà vạt', "fee": 0.1450},
        {"category": 'Mẹ & Bé - Thời trang trẻ em - Phụ kiện thời trang cho trẻ em - Đồng hồ', "fee": 0.1400},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi hành động & đồ chơi nhân vật', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi xây dựng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi vỏ nhộng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi rèn luyện ngón tay', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Mạt chược', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi xe & Mô hình', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi mới lạ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Chơi đồ hàng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Búp bê & rạp múa rối bước', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi Slime & Squishy', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Con quay', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Đồ chơi giảm căng thẳng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi cổ điển & mới lạ - Yo-yo', "fee": 0.1500},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Búp bê & Gấu bông - Phụ kiện búp bê', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Búp bê & Gấu bông - Nhà búp bê & Bộ đồ chơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Búp bê & Gấu bông - Búp bê', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Búp bê & Gấu bông - Gấu bông', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Vẽ & Làm thủ công', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Thám tử & điệp viên', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Thẻ flash', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Đồ chơi học ngôn ngữ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Đồ chơi toán học', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Đồ chơi âm nhạc', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Đồ chơi khoa học & công nghệ', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Đồ chơi xếp hình', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi giáo dục - Máy tính bảng đồ chơi & Máy tính đồ chơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi phun & Súng đồ chơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Bong bóng', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi bay', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Diều & Vòng quay gió', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Trò chơi bắn bi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi khám phá thiên nhiên', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Thiết bị sân chơi', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi nhà, lều & đường hầm', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi bể bơi, nước & cát', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi ngồi lái', "fee": 0.1350},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Đồ chơi thể thao', "fee": 0.1300},
        {"category": 'Mẹ & Bé - Đồ chơi & sở thích - Đồ chơi thể thao & ngoài trời - Kiếm & đao đồ chơi', "fee": 0.1300},
    ])

    st.markdown("""
    <style>
    /* ---------- HEADER ---------- */
    .app-header {
        display:flex;
        flex-direction:column;
        align-items:center;
        gap:10px;
        margin-bottom:28px;
    }

    .app-title {
        font-size: 48px;
        font-weight: 900;
        margin: 0;

        background: linear-gradient(
            90deg,
            #000000,   /* TikTok black */
            #ff0050,   /* TikTok pink */
            #00f2ea    /* TikTok cyan */
        );

        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }

    .app-subtitle {
        display:inline-flex;
        align-items:center;
        gap:8px;
        background:#f1f5f9;
        padding:6px 16px;
        border-radius:999px;
        font-size:13px;
        color:#475569;
        font-weight:500;
    }

    /* ---------- BADGE ---------- */
    .badge {
        display:inline-block;
        margin-top:10px;
        padding:4px 12px;
        border-radius:999px;
        font-size:12px;
        font-weight:700;
    }

    .badge-normal {
        background:#e0f2fe;
        color:#0369a1;
    }

    .badge-mall {
        background:#ffe4e6;
        color:#be123c;
    }

    /* ---------- FEE ---------- */
    .fee-highlight {
        margin-top:10px;
        background:#f8fafc;
        border:1px dashed #cbd5e1;
        padding:10px 12px;
        border-radius:12px;
        font-size:13px;
        color:#334155;
    }

    /* ---------- RADIO & SELECT ---------- */
    div[data-baseweb="radio"] label {
        font-size:14px;
        font-weight:500;
    }

    div[data-baseweb="select"] > div {
        border-radius:12px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ======================
    # HEADER
    # ======================
    st.markdown("""
    <style>
    .shop-card {
        border-radius: 16px;
        padding: 18px;
        cursor: pointer;
        border: 2px solid transparent;
        background: #f8fafc;
        transition: all 0.25s ease;
        height: 100%;
    }

    .shop-card:hover {
        transform: translateY(-2px);
        background: #f1f5f9;
    }

    .shop-card.active-normal {
        border-color: #ff0050;
        background: #fff1f5;
    }

    .shop-card.active-mall {
        border-color: #2563eb;
        background: #eff6ff;
    }

    .shop-title {
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 4px;
    }

    .shop-desc {
        font-size: 13px;
        color: #64748b;
    }

    .shop-badge {
        display: inline-block;
        margin-top: 10px;
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 600;
    }

    .badge-normal {
        background: #ff0050;
        color: white;
    }

    .badge-mall {
        background: #2563eb;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="app-header">
        <div class="app-title">TikTok Profit Calculator</div>
        <div class="app-subtitle">📊 Công cụ tính lợi nhuận TikTok Shop</div>
    </div>
    """, unsafe_allow_html=True)
    # ======================
    # INPUT SECTION
    # ======================
    st.markdown('<div class="section-title">📦 Ngành hàng</div>',
                unsafe_allow_html=True)
    st.write("")
    selected_category = st.selectbox(
        label="Chọn ngành hàng",
        options=categories,
        index=0,
        label_visibility="collapsed"
    )

    fee_rate = categories.loc[
        categories["category"] == selected_category, "fee"
    ].values[0]

    st.markdown(
        f"""
        <div class="fee-highlight">
            💰 Phí nền tảng: <b>{fee_rate*100:.2f}%</b>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)
    ###########
    

    st.markdown("""
    <style>
    /* ===== TITLE ===== */
    .price-title {
        font-size: 24px;
        font-weight: 700;
        color: #111827;
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 4px;
    }

    /* ===== HINT ===== */
    .price-hint {
        font-size: 12px;
        color: #6b7280;
        margin-bottom: 10px;
    }

    /* ===== NUMBER INPUT STYLE ===== */
    div[data-baseweb="input"] {
        border-radius: 14px !important;
        border: 1px solid #e5e7eb !important;
        background: #ffffff !important;
        box-shadow: inset 0 1px 2px rgba(0,0,0,0.04);
    }

    /* Focus */
    div[data-baseweb="input"]:focus-within {
        border-color: #ff0050 !important;
        box-shadow: 0 0 0 3px rgba(255,0,80,0.15) !important;
    }

    /* Input text */
    input[type="number"] {
        font-size: 16px !important;
        font-weight: 700 !important;
        color: #111827 !important;
        padding: 10px 12px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    cot1, cot2 = st.columns(2)

    with cot1:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            <div class="">
                <div class="price-title">🏷️ Giá bán</div>
                <div class="price-hint">Giá niêm yết trên TikTok</div>
            """, unsafe_allow_html=True)

            sell_price = st.number_input(
                "Giá bán (VNĐ)",
                min_value=0.0,
                value=185000.0,
                step=500.0,
                label_visibility="collapsed"
            )

            st.markdown("</div>", unsafe_allow_html=True)

        with col2:

            st.markdown("""
            <div class="">
                <div class="price-title">🎟️ Voucher</div>
                <div class="price-hint">Tổng Voucher (VNĐ)</div>
            """, unsafe_allow_html=True)
            voucher_total = st.number_input(
                "Tổng Voucher (VNĐ)",
                min_value=0,
                value=0,
                step=1000,
                label_visibility="collapsed"
            )

        # ======================
        # VOUCHER INPUT
        # ======================
        cofund_rate = st.number_input(
            "🤝 TikTok tài trợ voucher (%)",
            min_value=0.0,
            max_value=100.0,
            value=40.0,
            step=0.1,
        ) / 100

        # ======================
        # CO-FUND LOGIC
        # ======================

        # Khách thực trả
        customer_pay = max(sell_price - voucher_total, 0)

        # TikTok hỗ trợ
        tiktok_support = voucher_total * cofund_rate

        # Shop chịu
        shop_voucher_fee = voucher_total - tiktok_support

        # Shop thực nhận
        seller_revenue = sell_price - shop_voucher_fee

        # ======================
        # DISPLAY
        # ======================

        # ======================
        # MAIN CARD
        # ======================
        v0, v1, v2 = st.columns(3)
        with v0:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    💰 Giá khách thanh toán
                </div>
                <div class="metric-value main-price">
                    {customer_pay:,.0f} đ
                </div>
            </div>
            """, unsafe_allow_html=True)

        with v1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    🤝 TikTok tài trợ
                </div>
                <div class="metric-value">
                    {tiktok_support:,.0f} đ
                </div>
            </div>
            """, unsafe_allow_html=True)

        with v2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">
                    🏪 Shop chịu
                </div>
                <div class="metric-value">
                    {shop_voucher_fee:,.0f} đ
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ======================
        # FINAL
        # ======================

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                💵 Doanh thu Shop ghi nhận
            </div>
            <div class="metric-value final-price">
                {seller_revenue:,.0f} đ
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with cot2:
        # ======================
        # CHI PHÍ KHÁC
        # ======================
        # st.markdown('<div class="section-title">Chi phí khác</div>',
        #             unsafe_allow_html=True)
        st.markdown("""
            <div class="">
                <div class="price-title">💸 Giá nhập</div>
                <div class="price-hint">Chi phí nhập 1 sản phẩm</div>
            """, unsafe_allow_html=True)

        cost_price = st.number_input(
            "Giá nhập (VNĐ)",
            min_value=0.0,
            value=0.0,
            step=500.0,
            label_visibility="collapsed"
        )

        st.markdown("</div>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)

        with c1:
            affiliate_fee = st.number_input(
                "✏️ Affiliate (%)",
                min_value=0.0,
                max_value=50.0,
                value=0.0,
                step=0.1
            ) / 100

            transaction_fee_rate = st.number_input(
                "Transaction fee (%)",
                min_value=0.0,
                max_value=50.0,
                value=6.0,  # New change
                step=0.5
            ) / 100

        with c2:

            ads_fee = st.number_input(
                "✏️ Quảng cáo (%)",
                min_value=0.0,
                max_value=50.0,
                value=0.0,
                step=0.5
            ) / 100

            extra_voucher_rate = st.number_input(
                "Voucher Extra (%)",
                min_value=0.0,
                max_value=50.0,
                value=4.0,  # New change
                step=0.5
            ) / 100

            SFR_service_fee = st.number_input(
                "Phí SFR service (VNĐ)",
                min_value=0,
                value=1620,
                step=500
            )

        with c3:
            packing_fee = st.number_input(
                "✏️ Phí đóng gói (VNĐ)",
                min_value=0,
                value=0,
                step=500
            )

            handling_fee = st.number_input(
                "Phí xử lý đơn (VNĐ)",
                min_value=0,
                value=3000,
                step=500
            )

            tax_fee = st.number_input(
                "Thuế (%)",
                min_value=0.0,
                max_value=20.0,
                value=1.5,
                step=0.1
            ) / 100

    # ======================
    # CALCULATION
    # ======================

    platform_fee = seller_revenue * fee_rate
    affiliate_cost = seller_revenue * affiliate_fee
    ads_cost = seller_revenue * ads_fee
    tax_cost = seller_revenue * tax_fee

    # Voucher tối đa 50k
    extra_voucher_raw = seller_revenue * extra_voucher_rate
    extra_voucher = min(extra_voucher_raw, 50000)

    transaction_fee = seller_revenue * transaction_fee_rate

    # Tổng phí vận hành
    total_fee = (
        platform_fee
        + affiliate_cost
        + ads_cost
        + tax_cost
        + extra_voucher
        + transaction_fee
        + packing_fee
        + handling_fee
        + SFR_service_fee
    )

    # Lợi nhuận cuối
    profit = seller_revenue - cost_price - total_fee

    # Margin thực
    margin = profit / seller_revenue if seller_revenue > 0 else 0

    # ======================
    # RESULT CARDS
    # ======================
    st.markdown('<div class="section-title">Kết quả</div>',
                unsafe_allow_html=True)

    r1, r2, r3 = st.columns(3)
    profit_class = "profit-positive" if profit >= 0 else "profit-negative"

    # --- LỢI NHUẬN ---
    r1.markdown(f"""
    <div class="result-card card-profit">
        <div class="result-header">
            <div class="result-title">Lợi nhuận</div>
            <div class="result-icon">💰</div>
        </div>
        <div class="result-value {profit_class}">
            {profit:,.0f} VNĐ
        </div>
        <div class="sub-note">
            Sau tất cả chi phí
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- BIÊN LỢI NHUẬN ---
    r2.markdown(f"""
    <div class="result-card card-margin">
        <div class="result-header">
            <div class="result-title">Biên lợi nhuận</div>
            <div class="result-icon">📈</div>
        </div>
        <div class="result-value margin-color">
            {margin:.2%}
        </div>
        <div class="sub-note">
            Lợi nhuận / Giá bán
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- TỔNG CHI PHÍ ---
    r3.markdown(f"""
    <div class="result-card card-cost">
        <div class="result-header">
            <div class="result-title">Tổng chi phí</div>
            <div class="result-icon">🧾</div>
        </div>
        <div class="result-value cost-color">
            {total_fee:,.0f} VNĐ
        </div>
        <div class="sub-note">
            Phí + Thuế + Voucher
        </div>
    </div>
    """, unsafe_allow_html=True)
    # ======================
    # DETAIL TABLE
    # ======================
    st.write("")
    st.markdown('<div class="section-title">Chi tiết chi phí</div>',
                unsafe_allow_html=True)

    fee_table = pd.DataFrame({
        "Loại phí": [
            "Phí nền tảng",
            "Phí giao dịch",
            "Affiliate",
            "Quảng cáo",
            "Thuế",

            "Voucher Extra",
            "Đóng gói",
            "Xử lý đơn",
            "SFR service"
        ],
        "Số tiền (VNĐ)": [
            platform_fee,
            transaction_fee,
            affiliate_cost,
            ads_cost,
            tax_cost,
            extra_voucher,
            packing_fee,
            handling_fee,
            SFR_service_fee
        ]
    })

    st.dataframe(
        fee_table.style.format({"Số tiền (VNĐ)": "{:,.0f}"}),
        width="stretch"
    )


elif platform == "Shopee":
    # ======================
    # DATA NGÀNH HÀNG
    # ======================
    categories_sp = pd.DataFrame([
        {"category": "Thực phẩm và đồ uống - Gia vị & Hương liệu", "fee": 0.10},
        {"category": 'Máy tính & Laptop - Máy Tính Bàn - Máy Tính All in one',
            "fee": 0.025000},
        {"category": 'Máy tính & Laptop - Máy Tính Bàn - Bộ Máy Tính Bàn', "fee": 0.020000},
        {"category": 'Máy tính & Laptop - Máy Tính Bàn - Máy Tính Mini', "fee": 0.025000},
        {"category": 'Máy tính & Laptop - Máy Tính Bàn - Khác', "fee": 0.025000},
        {"category": 'Máy tính & Laptop - Máy Tính Bàn - Máy Chủ', "fee": 0.025000},
        {"category": 'Máy tính & Laptop - Laptop', "fee": 0.020000},
        {"category": 'Máy tính & Laptop - Màn Hình', "fee": 0.020000},
        {"category": 'Điện Thoại & Phụ Kiện - Điện thoại', "fee": 0.020000},
        {"category": 'Điện Thoại & Phụ Kiện - Máy tính bảng', "fee": 0.020000},
        {"category": 'Thiết Bị Âm Thanh - Amply và đầu chỉnh âm', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Cáp âm thanh/ video & Đầu chuyển', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Tai nghe nhét tai & chụp tai', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Dàn âm thanh - Thu sóng AV', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Dàn âm thanh - Hệ thống âm thanh giải trí tại gia', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Dàn âm thanh - Khác', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Dàn âm thanh - Loa', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Máy nghe nhạc - CD, DVD & Bluray', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Máy nghe nhạc - MP3 & MP4', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Máy nghe nhạc - Khác', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Máy nghe nhạc - Radio & Cát-sét', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Máy nghe nhạc - Máy ghi âm', "fee": 0.100000},
        {"category": 'Thiết Bị Âm Thanh - Micro thu âm', "fee": 0.120000},
        {"category": 'Thiết Bị Âm Thanh - Khác', "fee": 0.120000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Đế pin', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Bộ sạc pin', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Túi đựng máy ảnh',
            "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Phụ kiện đèn Flash',
            "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Đèn Flash', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Tay cầm chống rung',
            "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Thiết bị ánh sáng và phòng chụp', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Khác', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Giấy & phim in ảnh',
            "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Máy in ảnh', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện máy ảnh - Chân máy ảnh', "fee": 0.110000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Bóng thổi bụi', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Bộ vệ sinh máy ảnh', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Tủ & hộp chống ẩm', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Bút lau & bàn chải làm sạch ống kính', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Khác', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện chăm sóc máy ảnh - Gói hút ẩm', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy quay hành động', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy ảnh film', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy ảnh cơ/DSLRs', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy ảnh chụp lấy liền', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy ảnh không gương lật', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Khác', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy ảnh kỹ thuật số', "fee": 0.075000},
        {"category": 'Cameras & Flycam - Máy ảnh - Máy quay phim', "fee": 0.070000},
        {"category": 'Cameras & Flycam - Phụ kiện Flycam', "fee": 0.100000},
        {"category": 'Cameras & Flycam - Flycam', "fee": 0.090000},
        {"category": 'Cameras & Flycam - Phụ kiện ống kính - Kính lọc', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện ống kính - Nắp ống kính', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện ống kính - Loa che sáng ống kính', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện ống kính - Ngàm ống kính & Ngàm chuyển đổi ống', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Phụ kiện ống kính - Khác', "fee": 0.130000},
        {"category": 'Cameras & Flycam - Ống kính', "fee": 0.080000},
        {"category": 'Cameras & Flycam - Khác', "fee": 0.120000},
        {"category": 'Cameras & Flycam - Camera giám sát - Camera giám sát kết nối internet', "fee": 0.090000},
        {"category": 'Cameras & Flycam - Camera giám sát - Camera giả chống trộm', "fee": 0.090000},
        {"category": 'Cameras & Flycam - Camera giám sát - Đầu ghi hình', "fee": 0.090000},
        {"category": 'Cameras & Flycam - Camera giám sát - Khác', "fee": 0.090000},
        {"category": 'Cameras & Flycam - Camera giám sát - Camera ngụy trang',
            "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - Đĩa CD', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - USB & OTG', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - Thiết Bị Đựng Ổ Cứng', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - Ổ Cứng Di Động', "fee": 0.090000},
        {"category":
            'Máy tính & Laptop - Thiết Bị Lưu Trữ - Ổ Cứng Mạng (NAS)', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - Khác', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Lưu Trữ - Ổ Cứng SSD', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Quạt và Tản Nhiệt', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - VGA - Card Màn Hình', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Mainboard - Bo Mạch Chủ', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Ổ Đĩa Quang', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Khác', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Case Máy Tính',
            "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Nguồn Máy Tính',
            "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - CPU - Bộ Vi Xử Lý', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Ram Máy Tính', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Bo Mạch Âm Thanh', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Keo Tản Nhiệt',
            "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Linh Kiện Máy Tính - Bộ Lưu Điện', "fee": 0.075000},
        {"category": 'Máy tính & Laptop - Chuột & Bàn Phím - Bảng Vẽ Điện Tử',
            "fee": 0.060000},
        {"category": 'Máy tính & Laptop - Chuột & Bàn Phím - Bàn Phím Máy Tính',
            "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Chuột & Bàn Phím - Chuột Máy Tính', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Chuột & Bàn Phím - Khác', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ Chuyển Mạch KVM',
            "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ Phát Wifi', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Cáp Máy Tính', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ chia mạng', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Khác', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ Chuyển Đổi Mạng',
            "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Máy Chủ Máy In', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ Kích Wifi', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Mạng - Bộ Thu Wifi', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Thiết Bị Văn Phòng - Máy Chấm Công',
            "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Văn Phòng - Máy Đếm Tiền', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Văn Phòng - Khác', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Văn Phòng - Máy Hủy Tài Liệu', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Thiết Bị Văn Phòng - Máy Đánh Chữ', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Khác', "fee": 0.120000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Đế Tản Nhiệt', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Miếng Dán Bàn Phím', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Pin Laptop', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Bộ Sạc Laptop', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Miếng Dán & Ốp Laptop', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Bàn Laptop', "fee": 0.110000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Bàn Di Chuột', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Khác', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Bộ chia cổng USB & Đọc thẻ nhớ', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Thiết Bị Truyền Hình Hội Nghị', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phụ Kiện Máy Tính - Webcam', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Máy In & Máy Scan - Máy In 3D', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Máy In & Máy Scan - Mực In & Khay Mực', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Máy In & Máy Scan - Khác', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Máy In & Máy Scan - Máy In, Máy Scan & Máy Photo', "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Máy In & Máy Scan - Máy In Mã Vạch',
            "fee": 0.090000},
        {"category": 'Máy tính & Laptop - Phần Mềm', "fee": 0.110000},
        {"category": 'Gaming & Console - Phụ kiện console', "fee": 0.110000},
        {"category": 'Gaming & Console - Máy chơi game - Game Gameboy', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Nintendo DS', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Khác', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Game Playstation', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - PS Vita', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - PSP', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Switch', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Wii', "fee": 0.085000},
        {"category": 'Gaming & Console - Máy chơi game - Xbox', "fee": 0.085000},
        {"category": 'Gaming & Console - Khác', "fee": 0.120000},
        {"category": 'Gaming & Console - Video Games - Game Gameboy', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Nintendo DS', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Khác', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Game PC', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Game Playstation', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - PS Vita', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - PSP', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Switch', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Wii', "fee": 0.110000},
        {"category": 'Gaming & Console - Video Games - Xbox', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Pin', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thuốc lá điện tử', "fee": 0.130000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Chuông cửa', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Ổ cắm điện & Dây nối', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Thiết bị an toàn điện tử', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Thiết bị tiết kiệm điện', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Thiết bị báo động nhà ở', "fee": 0.130000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Thiết bị chống sấm sét', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Khác', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Mạch điện & Phụ tùng - Công tắc',
            "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi chiên không dầu', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy pha cà phê & Phụ kiện', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi chiên ngập dầu', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy rửa bát đĩa', "fee": 0.080000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy chế biến thực phẩm & Xay thịt', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Tủ đông',
            "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy hút khói', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy ép, Xay sinh tố & Máy làm sữa đậu nành', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Ấm đun siêu tốc', "fee": 0.130000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Lò vi sóng', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy trộn thực phẩm', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi nấu đa năng', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Khác', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Lò nướng',
            "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi áp suất', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Tủ lạnh',
            "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi cơm điện', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Nồi nấu chậm & Dụng cụ nấu chân không', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Dụng cụ nấu đặc biệt', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Lò sưởi, Bếp từ & Bộ điều chỉnh gas', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy nướng bánh', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Máy lọc nước', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Đồ gia dụng nhà bếp - Tủ ủ rượu',
            "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Thiết bị làm mát', "fee": 0.105000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Thiết bị sấy khô nệm & Giày', "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Máy sưởi', "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Khác', "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Máy giặt & Máy sấy', "fee": 0.085000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng lớn - Máy nước nóng', "fee": 0.090000},
        {"category": 'Thiết Bị Điện Gia Dụng - Khác', "fee": 0.120000},
        {"category": 'Thiết Bị Điện Gia Dụng - Máy chiếu & Phụ kiện - Khác', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Máy chiếu & Phụ kiện - Bút trình chiếu', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Máy chiếu & Phụ kiện - Máy chiếu & Màn hình chiếu', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điều khiển từ xa', "fee": 0.130000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Thiết bị xử lý không khí', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Thiết bị vệ sinh chân & Thư giãn', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Bàn là khô & Hơi nước', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Khác', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Máy may & Phụ kiện', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Điện thoại', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Máy hút bụi & Thiết bị làm sạch sàn', "fee": 0.100000},
        {"category": 'Thiết Bị Điện Gia Dụng - Thiết bị điện gia dụng nhỏ - Máy tăm nước', "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Tivi & Phụ kiện - Khác', "fee": 0.080000},
        {"category": 'Thiết Bị Điện Gia Dụng - Tivi & Phụ kiện - Ăng ten Tivi',
            "fee": 0.080000},
        {"category": 'Thiết Bị Điện Gia Dụng - Tivi & Phụ kiện - Tivi box & Đầu thu kỹ thuật số', "fee": 0.080000},
        {"category": 'Thiết Bị Điện Gia Dụng - Tivi & Phụ kiện - Giá treo tivi',
            "fee": 0.110000},
        {"category": 'Thiết Bị Điện Gia Dụng - Tivi & Phụ kiện - Tivi', "fee": 0.075000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Cáp, sạc & bộ chuyển đổi', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Vỏ bao, Ốp lưng & Miếng dán', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Thiết bị trình chiếu',
            "fee": 0.130000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Thẻ nhớ', "fee": 0.130000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Đèn flash điện thoại & Đèn selfie', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Ống kính điện thoại',
            "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Túi đựng điện thoại',
            "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Khác', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Kẹp điện thoại', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Dây đeo điện thoại & Móc khóa', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Bộ phát Wifi bỏ túi',
            "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Sạc dự phòng & Pin', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Miếng dán màn hình', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Phụ kiện selfie', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Bút cảm ứng', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Quạt USB & Quạt điện thoại', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Đèn USB & Đèn điện thoại', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Phụ kiện - Phụ kiện cho đồng hồ thông minh', "fee": 0.150000},
        {"category": 'Điện Thoại & Phụ Kiện - Khác', "fee": 0.120000},
        {"category": 'Điện Thoại & Phụ Kiện - Thẻ sim', "fee": 0.120000},
        {"category": 'Điện Thoại & Phụ Kiện - Bộ đàm', "fee": 0.120000},
        {"category": 'Điện Thoại & Phụ Kiện - Thiết bị đeo thông minh - Thiết bị định vị GPS', "fee": 0.110000},
        {"category": 'Điện Thoại & Phụ Kiện - Thiết bị đeo thông minh - Khác',
            "fee": 0.110000},
        {"category": 'Điện Thoại & Phụ Kiện - Thiết bị đeo thông minh - Đồng hồ thông minh & Vòng đeo tay sức khỏe', "fee": 0.110000},
        {"category": 'Điện Thoại & Phụ Kiện - Thiết bị đeo thông minh - Thiết bị thực tế ảo', "fee": 0.110000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Nha khoa', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Hỗ trợ tăng cơ',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Salon tóc', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Chăm sóc sức khỏe', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sức khỏe & Làm đẹp - Spa & Massage',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sự kiện & Giải trí - Hòa nhạc & Triển lãm', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sự kiện & Giải trí - Sự kiện & Hội thảo', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sự kiện & Giải trí - Vé xem phim - Kịch', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sự kiện & Giải trí - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Sự kiện & Giải trí - Công viên giải trí', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nhà hàng & Ăn uống - Ăn tại chỗ & Mang đi', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nhà hàng & Ăn uống - Giao thức ăn', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nhà hàng & Ăn uống - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Khóa học', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Lắp đặt sửa chữa máy lạnh', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Giao & Vận chuyển hàng hóa', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Thiết kế', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Dọn dẹp nhà cửa', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Bảo hiểm', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Dịch vụ khác - Gói chụp hình', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mã quà tặng Shopee - Digital Products', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mã quà tặng Shopee - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mã quà tặng Shopee - Shopee Official',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mã quà tặng Shopee - Phí quảng cáo Shopee', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mua sắm - Trung tâm thương mại', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mua sắm - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Mua sắm - Siêu thị', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nạp tiền tài khoản - Internet & Truyền hình cáp', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nạp tiền tài khoản - Gói data 3G/4G',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nạp tiền tài khoản - Nạp trực tiếp & Mua mã thẻ', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Nạp tiền tài khoản - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Gọi xe', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Đặt phòng', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Vé xe buýt', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Thuê phương tiện', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Vé máy bay', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Suối nước nóng',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Khác', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Tour du lịch',
            "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Du lịch & Khách sạn - Vé tàu lửa', "fee": 0.130000},
        {"category": 'Voucher & Dịch vụ - Thanh toán hóa đơn', "fee": 0.130000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Túi xách & vali', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Thắt lưng', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Chụp tai', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Kính mắt', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Găng tay', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Phụ kiện lông', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Mũ & mũ lưỡi trai', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Trang sức', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Khác', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Đồ đi mưa', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Khăn', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Tất', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Phụ kiện trẻ em & trẻ sơ sinh - Đồng hồ', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Bộ đồ liền thân', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Bottoms', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Dresses', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Khác',
            "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Áo khoác nhẹ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Bộ Đồ Thể Thao', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Đồ ngủ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Đồ bơi', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Áo', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo trẻ em - Áo khoác mùa đông', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Bao tay trẻ em & Tất',
            "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Bottoms', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Đồ hóa trang', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Khác',
            "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Áo khoác', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Đồ ngủ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Com lê & đồ bộ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Đồ bơi', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Áo',
            "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé trai - Đồ lót', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Bốt', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Dép xỏ ngón', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Giày tây', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Giày lười', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Khác', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Xăng-đan', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé trai - Giày thể thao', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Bottoms', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Đồ hóa trang', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Dresses', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Khác',
            "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Áo khoác', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Đồ liền thân', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Đồ ngủ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Com lê & đồ bộ', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Đồ bơi', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Áo', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Quần áo bé gái - Đồ lót', "fee": 0.165000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Bốt', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Giày bệt',
            "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Dép xỏ ngón', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Giày lười', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Khác', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Xăng-đan',
            "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Giày bé gái - Giày thể thao', "fee": 0.155000},
        {"category": 'Thời trang trẻ em & trẻ sơ sinh - Khác', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Bộ phụ kiện', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Trâm & Ghim cài áo',
            "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Mặt dây chuyền và Charm', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Măng sét nam', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Khăn tay', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Khẩu trang thời trang', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Khác', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Miếng vá áo', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện thêm - Hình xăm dán', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Lắc chân', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Thắt lưng', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Vòng tay & Lắc tay', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Bông tai', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Kính mắt - Hộp kính và phụ kiện', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Kính mắt - Gọng kính', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Kính mắt - Khác', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Kính mắt - Kính mát', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Anklets', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Bracelets & Bangles',
            "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Trâm & Ghim cài áo',
            "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Mặt dây chuyền và Charm', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Earrings', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Jewellery Set', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Necklaces', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Khác', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Fine Jewelry - Rings', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Găng tay', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Kẹp tóc', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Đồ buộc tóc & Nơ', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Băng đô tóc', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Cài tóc, vương miện cài tóc', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Khác', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Phụ kiện tóc - Tóc giả & Tóc nối',
            "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Mũ', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Kim loại quý - Kim cương', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Kim loại quý - Ngọc bích, Cẩm thạch', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Kim loại quý - Khác', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Kim loại quý - Platinum & Vàng', "fee": 0.145000},
        {"category": 'Phụ Kiện Thời Trang - Kim loại quý - Bạc', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Dây chuyền', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Cà vạt & Nơ cổ', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Khác', "fee": 0.165000},
        {"category": 'Phụ Kiện Thời Trang - Nhẫn', "fee": 0.155000},
        {"category": 'Phụ Kiện Thời Trang - Khăn choàng', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Ba lô', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Cặp xách công sở', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Ví cầm tay', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Túi đeo chéo', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Cặp laptop - Ba lô laptop', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Cặp laptop - Túi & cặp đựng laptop', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Cặp laptop - Túi chống sốc laptop', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Cặp laptop - Khác', "fee": 0.165000},
        {"category": 'Túi Ví Nam - Khác', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Túi tote', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Túi đeo hông & Túi đeo ngực', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Ví gập đôi & gập ba', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Ví đựng thẻ', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Ví đựng tiền xu', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Ví dài', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Khác', "fee": 0.155000},
        {"category": 'Túi Ví Nam - Bóp/ Ví - Ví đựng điện thoại & chìa khóa', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ hóa trang', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Hoodie & Áo nỉ - Áo hoodie', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Hoodie & Áo nỉ - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Hoodie & Áo nỉ - Áo nỉ', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ lót - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ lót - Sexy Innerwear', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ lót - Đồ lót giữ nhiệt', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ lót - Áo lót', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ lót - Quần lót', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo khoác - Áo Khoác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo khoác - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo khoác - Áo khoác vest', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo khoác - Áo khoác mùa đông & Áo choàng', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Quần jean', "fee": 0.145000},
        {"category": 'Thời Trang Nam - Trang phục ngành nghề', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Quần dài - Quần túi hộp', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Quần dài - Quần jogger', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Quần dài - Khác', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Quần dài - Quần dài', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Sets', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Quần đùi', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Đồ ngủ', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Vớ/ Tất', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Com lê - Khác', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Com lê - Áo Khoác & Blazer', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Com lê - Quần âu', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Com lê - Bộ Com lê', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Com lê - Áo vest & Gi lê', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Áo len', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo - Áo polo', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo - Áo sơ mi', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo - Áo Thể Thao', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Áo - Áo ba lỗ', "fee": 0.165000},
        {"category": 'Thời Trang Nam - Trang phục truyền thống - Bottoms', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Trang phục truyền thống - Khác', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Trang phục truyền thống - Bộ Đồ Thể Thao', "fee": 0.155000},
        {"category": 'Thời Trang Nam - Trang phục truyền thống - Áo', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Bốt - Bốt thời trang', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Bốt - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Bốt - Bốt đi mưa', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Bốt - Bốt bảo hộ', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Giày tây lười', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Giày Oxfords & Giày buộc dây', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Xăng-đan & Dép - Dép xỏ ngón', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Xăng-đan & Dép - Dép mát-xa', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Xăng-đan & Dép - Dép đi trong nhà', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Xăng-đan & Dép - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Xăng-đan & Dép - Xăng-đan', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Dụng cụ chăm sóc & Vệ sinh giày', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Khử mùi giày dép', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Cây đón gót & Giữ form giày', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Lót giày', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Phụ kiện giày dép - Dây giày', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Giày sục', "fee": 0.155000},
        {"category": 'Giày Dép Nam - Giày thể thao/ Sneakers', "fee": 0.155000},
        {"category": "Muslim Fashion - Kid Muslim Wear - Girl's Muslim Attire",
            "fee": 0.155000},
        {"category": 'Muslim Fashion - Men Muslim Wear - Sarong', "fee": 0.155000},
        {"category": 'Muslim Fashion - Prayer Attire & Equipment - Peci, Songkok & Kopiah', "fee": 0.155000},
        {"category": 'Muslim Fashion - Sets', "fee": 0.155000},
        {"category": 'Muslim Fashion - Women Muslim Wear - Accessories', "fee": 0.155000},
        {"category": 'Muslim Fashion - Women Muslim Wear - Bottoms', "fee": 0.155000},
        {"category": 'Muslim Fashion - Women Muslim Wear - Dresses', "fee": 0.155000},
        {"category": 'Muslim Fashion - Women Muslim Wear - Veils', "fee": 0.155000},
        {"category": 'Thể Thao & Dã Ngoại - Khác', "fee": 0.155000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Túi Chống Thấm', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Đồ Bảo Hộ Gym', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Dụng Cụ Bảo Vệ Miệng & Băng Keo Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Khác', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Áo Mưa', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Túi Đựng Giày', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Mũ Thể Thao & Dã Ngoại', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Băng Đô Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Vòng Tay Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Đồng Hồ Bấm Giây & Máy Đếm Bước Chân', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Phụ Kiện Tập Luyện', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Phụ Kiện Thể Thao & Dã Ngoại - Ô/Dù', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Bottoms', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Áo Khoác', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Áo CLB', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Thời Trang Thể Thao Trẻ Em', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Khác', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Bộ Đồ Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Áo Lót Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Đồ Bơi', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Thời Trang Thể Thao & Dã Ngoại - Áo Thể Thao', "fee": 0.165000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bắn Cung', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Cầu Lông', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Chày & Bóng Ném', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Rổ', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bida',
            "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Thể Thao Ván Trượt', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Chèo Thuyền', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Đấm bốc & Võ Tổng Hợp', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Cắm Trại & Dã ngoại', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Đạp Xe', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Ném Phi Tiêu', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Câu Cá', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Thiết Bị Thể Thao', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Golf',
            "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Trượt Tuyết & Thể Thao Mùa Đông', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Khác',
            "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Leo Núi', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Bầu Dục', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bắn Súng & Game Sinh Tồn', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Đá, Futsal & Cầu Mây', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Quần', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Lướt Ván', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bơi Lội & Lặn', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Bàn', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Tennis', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Bóng Chuyền', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Dụng Cụ Thể Thao & Dã Ngoại - Yoga & Pilates', "fee": 0.135000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Cầu Lông', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Bóng Rổ', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Futsal', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Dã Ngoại', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Thể Thao Trẻ Em', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Khác', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Chạy Bộ', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Bóng Đá', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Tennis', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Tập Luyện', "fee": 0.145000},
        {"category": 'Thể Thao & Dã Ngoại - Giày Thể Thao - Giày Bóng Chuyền',
            "fee": 0.145000},
        {"category": 'Du lịch & Hành lý - Vali', "fee": 0.135000},
        {"category": 'Du lịch & Hành lý - Khác', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Khóa vali', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Áo trùm vali', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Cân hành lý', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Dây đai vali', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Thẻ hành lý', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Khác', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Ví hộ chiếu', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Túi du lịch nhiều ngăn', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Gối & Bịt mắt', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Phụ kiện du lịch - Bộ chiết mỹ phẩm',
            "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Túi du lịch - Túi dây rút', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Túi du lịch - Túi trống', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Túi du lịch - Túi gấp gọn', "fee": 0.155000},
        {"category": 'Du lịch & Hành lý - Túi du lịch - Khác', "fee": 0.155000},
        {"category": 'Đồng Hồ - Đồng hồ nam', "fee": 0.155000},
        {"category": 'Đồng Hồ - Khác', "fee": 0.155000},
        {"category": 'Đồng Hồ - Bộ đồng hồ & Đồng hồ cặp', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Pin đồng hồ', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Hộp đựng đồng hồ', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Khóa đồng hồ', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Khác', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Dụng cụ sửa chữa', "fee": 0.155000},
        {"category": 'Đồng Hồ - Phụ kiện đồng hồ - Dây đồng hồ', "fee": 0.155000},
        {"category": 'Đồng Hồ - Đồng hồ nữ', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Ba lô', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Dụng cụ treo/đựng túi', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Túi đa ngăn tiện ích', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Dây đeo túi', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Charm và phụ kiện gắn túi', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Dụng cụ vệ sinh và chăm sóc túi', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Phụ kiện túi - Khác', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Ví dự tiệc & Ví cầm tay', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Túi đeo chéo', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Cặp laptop - Ba lô laptop', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Cặp laptop - Túi & cặp đựng laptop', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Cặp laptop - Túi chống sốc laptop', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Cặp laptop - Khác', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Khác', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Túi quai xách', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Túi tote', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Túi đeo hông & Túi đeo ngực', "fee": 0.165000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Ví gập đôi & gập ba', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Ví đựng thẻ', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Ví đựng tiền xu', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Ví dài', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Khác', "fee": 0.155000},
        {"category": 'Túi Ví Nữ - Bóp/ Ví - Ví đựng điện thoại & chìa khóa', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Đồ hóa trang', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đầm', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Vải - Vải Batik', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải canvas', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải cotton', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải denim', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Vải - Vải da', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Khác', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải nhung, lụa, satin', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải nylon', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Vải - Vải len', "fee": 0.145000},
        {"category": 'Thời Trang Nữ - Hoodie & Áo nỉ - Áo hoodie', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Hoodie & Áo nỉ - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Hoodie & Áo nỉ - Áo nỉ', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo khoác - Áo blazer', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Áo khoác - Áo choàng', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Áo khoác - Áo Khoác', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Áo khoác - Khác', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Áo khoác - Áo khoác vest', "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Áo khoác - Áo khoác mùa đông & Áo choàng',
            "fee": 0.155000},
        {"category": 'Thời Trang Nữ - Quần jean', "fee": 0.165000},
        {"category":
            'Thời Trang Nữ - Đồ liền thân - Đồ bay (Jumpsuits)', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ liền thân - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ liền thân - Quần yếm', "fee": 0.165000},
        {"category":
            'Thời Trang Nữ - Đồ liền thân - Đồ bay ngắn (playsuits)', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Phụ kiện đồ lót', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Áo ngực', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Quần lót', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Đồ lót bảo hộ', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Bộ Đồ Thể Thao', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Đồ lót gợi cảm', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Đồ định hình', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ lót - Đồ lót giữ nhiệt', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Đồ mặc cho con bú', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Quần bầu, Váy bầu', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Đầm bầu', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Bộ đồ bầu', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Áo bầu', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Áo ngực cho con bú', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ Bầu - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần - Quần legging', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần - Quần dài', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Sets - Bộ đồ đôi', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Sets - Bộ đồ gia đình', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Sets - Đồ lẻ', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Sets - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần đùi - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần đùi - Quần đùi', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Quần đùi - Quần váy', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Váy', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ ngủ - Áo choàng ngủ, Áo khoác kimono',
            "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ ngủ - Váy ngủ', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ ngủ - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Đồ ngủ - Pyjama', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Vớ/ Tất - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Vớ/ Tất - Quần tất', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Vớ/ Tất - Tất', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo len', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo liền thân', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo polo', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo sơ mi', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo Thể Thao', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo hai dây và ba lỗ', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Áo - Áo ống', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Trang phục truyền thống - Bottoms', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Trang phục truyền thống - Dresses', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Trang phục truyền thống - Khác', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Trang phục truyền thống - Bộ Đồ Thể Thao',
            "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Trang phục truyền thống - Áo', "fee": 0.165000},
        {"category": 'Thời Trang Nữ - Váy cưới', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Bốt - Bốt thời trang', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Bốt - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Bốt - Bốt đi mưa', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Xăng-đan và dép - Xăng-đan đế bằng', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Xăng-đan và dép - Dép xỏ ngón', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Xăng-đan và dép - Dép mát-xa', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Xăng-đan và dép - Dép đi trong nhà', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Xăng-đan và dép - Khác', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Giày đế bằng - Giày bale', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Giày đế bằng - Giày lười', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Giày đế bằng - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Giày đế bằng - Giày Oxford & Giày buộc dây',
            "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Giày đế bằng - Giày sục & Giày búp bê', "fee": 0.165000},
        {"category": 'Giày Dép Nữ - Giày cao gót', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Miếng lót giày', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Khác', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Dụng cụ chăm sóc & Vệ sinh giày', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Khử mùi giày dép', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Cây đón gót & Giữ form giày', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Phụ kiện giày dép - Dây giày', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Giày thể thao/ Sneakers', "fee": 0.155000},
        {"category": 'Giày Dép Nữ - Giày đế xuồng', "fee": 0.155000},
        {"category": 'Sức Khỏe - Thực phẩm chức năng - Hỗ trợ làm đẹp', "fee": 0.170000},
        {"category": 'Sức Khỏe - Thực phẩm chức năng - Hỗ trợ tăng cơ', "fee": 0.170000},
        {"category": 'Sức Khỏe - Thực phẩm chức năng - Khác', "fee": 0.170000},
        {"category": 'Sức Khỏe - Thực phẩm chức năng - Hỗ trợ kiểm soát cân nặng', "fee": 0.170000},
        {"category": 'Sức Khỏe - Thực phẩm chức năng - Hỗ trợ sức khỏe', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Bộ sản phẩm làm đẹp', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Dụng cụ làm thon gọn cơ thể',
            "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Dụng cụ chăm sóc da mặt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Dụng cụ chăm sóc tóc', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Khác', "fee": 0.170000},
        {"category": 'Sức Khỏe - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Kem & sữa dưỡng thể', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Khử mùi cơ thể', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Mặt nạ ủ cơ thể', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Dầu dưỡng da', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Tẩy tế bào chết cơ thể', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Xà phòng & sữa tắm', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Chăm sóc ngực', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Kem tẩy lông & wax lông', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Dầu massage', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Khác',
            "fee": 0.170000},
        {"category": 'Sắc Đẹp - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Chống nắng cho bé', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Dụng cụ trang điểm', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Dầu xả', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Thuốc nhuộm tóc', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Sản phẩm tạo kiểu tóc', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Sản phẩm dưỡng tóc', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tóc - Dầu gội', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tay, chân & móng - Chăm sóc chân', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tay, chân & móng - Chăm sóc tay', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tay, chân & móng - Chăm sóc móng', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc tay, chân & móng - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Trang điểm - Trang điểm mắt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Trang điểm - Trang điểm mặt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Trang điểm - Trang điểm môi', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Trang điểm - Tẩy trang', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Trang điểm - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc nam giới - Sữa tắm & chăm sóc cơ thể',
            "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc nam giới - Chăm sóc lông', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc nam giới - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc nam giới - Sản phẩm cạo râu & hớt tóc',
            "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc nam giới - Chăm sóc da', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Nước hoa', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Sản phẩm trị mụn', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Kem dưỡng sau chống nắng', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Giấy thấm dầu', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Sản phẩm dưỡng mắt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Mặt nạ', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Tẩy tế bào chết', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Kem chống nắng cho mặt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Sữa rửa mặt', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Xịt khoáng', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Kem dưỡng ẩm', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Dầu dưỡng ẩm', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Tinh chất dưỡng', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Sản phẩm dưỡng môi', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Khác', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Chăm sóc da mặt - Nước cân bằng da', "fee": 0.170000},
        {"category": 'Sức Khỏe - Hỗ trợ tình dục - Bao cao su', "fee": 0.170000},
        {"category": 'Sức Khỏe - Hỗ trợ tình dục - Bôi trơn', "fee": 0.170000},
        {"category": 'Sức Khỏe - Hỗ trợ tình dục - Khác', "fee": 0.170000},
        {"category": 'Sức Khỏe - Hỗ trợ tình dục - Tăng cường sinh lý', "fee": 0.170000},
        {"category": 'Sắc Đẹp - Dụng cụ làm đẹp - Dụng cụ tẩy lông', "fee": 0.170000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Tã người lớn', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Chăm sóc tai', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Chăm sóc mắt', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Chăm sóc phụ nữ', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Dung dịch sát khuẩn tay', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Chống muỗi & xua đuổi côn trùng', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Chăm sóc răng miệng', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Khác', "fee": 0.165000},
        {"category": 'Sức Khỏe - Chăm sóc cá nhân - Dụng cụ massage và trị liệu', "fee": 0.165000},
        {"category": 'Sức Khỏe - Vật tư y tế - Dụng cụ sơ cứu', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Kiểm tra và theo dõi sức khỏe',
            "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Hỗ trợ chấn thương và khuyết tật', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Dụng cụ thí nghiệm', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Bao tay và khẩu trang y tế', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Chăm sóc mũi cho bé', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Khác', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Thuốc không kê đơn', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Sản phẩm giảm đau dùng ngoài da',
            "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Prescription Medicine', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Cân sức khỏe và phân tích cơ thể', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Ống nghe y tế', "fee": 0.155000},
        {"category": 'Sức Khỏe - Vật tư y tế - Thuốc gia truyền', "fee": 0.155000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống có cồn - Bia và trái cây lên men', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống có cồn - Rượu mạnh', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống có cồn - Khác', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống có cồn - Rượu sake, soju & umeshu', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống có cồn - Rượu vang & Sâm panh', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Đồ trang trí', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Hương liệu', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Bột nở và muối nở',
            "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Bột pha sẵn', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Chất tạo màu', "fee": 0.150000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Khác', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Thanh chắn cửa & Cầu thang', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Bộ đệm cũi, Quây cũi & Thanh chắn giường', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Bọc góc & Cạnh', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Thiết bị giám sát trẻ', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Màn chống muỗi', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Khác', "fee": 0.150000},
        {"category": 'Mẹ & Bé - An toàn cho bé - Khóa & Dây đai an toàn', "fee": 0.150000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho cá', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho chim', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho mèo', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Snack cho mèo',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho chó', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Snack cho chó',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho bò sát', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Thức ăn cho thú nhỏ', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Thức ăn cho thú cưng - Snack cho thú nhỏ', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Chăm sóc sức khỏe - Tẩy giun & diệt bọ chét', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Chăm sóc sức khỏe - Dược phẩm', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Chăm sóc sức khỏe - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Chăm sóc sức khỏe - Vitamin & chất bổ sung dinh dưỡng', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Khác', "fee": 0.140000},
        {"category": 'Mẹ & Bé - Khác', "fee": 0.150000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Khay & Bồn vệ sinh cho mèo', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Tã cho thú cưng', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Khay huấn luyện vệ sinh cho chó', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Túi & Xẻng dọn vệ sinh', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Vệ sinh cho thú cưng - Lót chuồng cho thú nhỏ', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Phụ kiện thủy sinh', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Bát & dụng cụ ăn', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Vòng cổ, dây dắt & rọ mõm', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Nội thất cho thú cưng', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Đồ chơi', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Phụ kiện cho thú cưng - Thiết bị du lịch', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Giày, tất & bảo vệ móng', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Kính mắt', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Phụ kiện lông',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Mũ nón thú cưng',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Phụ kiện đeo cổ',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Khác', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Quần áo thú cưng', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Quần áo & phụ kiện - Áo mưa chó mèo',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Làm đẹp cho thú cưng - Chăm sóc móng',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Làm đẹp cho thú cưng - Chăm sóc lông',
            "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Làm đẹp cho thú cưng - Chăm sóc răng miệng', "fee": 0.140000},
        {"category": 'Chăm Sóc Thú Cưng - Làm đẹp cho thú cưng - Khác', "fee": 0.140000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Ghế rung, Ghế nhún & Xích đu tập đi', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Nôi & Cũi & Giường cho bé', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Khác', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Kệ & Tủ', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Xe tập đi', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi cho trẻ sơ sinh & trẻ nhỏ', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi lắp ráp', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Búp bê & Thú nhồi bông', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi giáo dục', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Khác', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi nhập vai', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi Robot', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Slime & Đồ chơi nhựa dẻo', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Đồ chơi vận động & Ngoài trời', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ chơi - Xe đồ chơi', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Ghế ngồi ô tô & xe máy', "fee": 0.140000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Xe đẩy', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Các loại bánh - Bánh mì', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Các loại bánh - Bánh kem', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Các loại bánh - Khác', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Các loại bánh - Bánh ngọt/ pastry',
            "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Nước có ga', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Thức uống Sô cô la', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Cà phê', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Siro pha', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Đồ tráng miệng', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Topping', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Nước tăng lực', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Nước trái cây lên men',
            "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Sữa thực vật', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Khác', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Bột pha', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Trà & trà túi lọc', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Trà thảo mộc', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ uống - Nước tinh khiết', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Ngũ cốc & mứt - Thanh dinh dưỡng',
            "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Ngũ cốc & mứt - Ngũ cốc', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Ngũ cốc & mứt - Mật ong và siro',
            "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Ngũ cốc & mứt - Mứt', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Ngũ cốc & mứt - Khác', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ chế biến sẵn - Đồ ăn chế biến sẵn', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ chế biến sẵn - Lẩu ăn liền', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ chế biến sẵn - Mì ăn liền', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Đồ chế biến sẵn - Cơm và cháo ăn liền', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Đồ chế biến sẵn - Khác', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Gói/ bột gia vị', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Phụ gia thực phẩm', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Bột phủ', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Dầu ăn', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Khác', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Gia vị & Hương liệu', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Sốt & súp ăn liền', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Đường', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nguyên liệu nấu ăn - Chất tạo ngọt', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Thực phẩm đóng hộp',
            "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Thực phẩm khô', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Mì', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Khác', "fee": 0.120000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Mì Ý', "fee": 0.120000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Rau củ ngâm', "fee": 0.120000},
        {"category": 'Thực phẩm và đồ uống - Nhu yếu phẩm - Gạo', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Thực phẩm đông lạnh chế biến sẵn', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Trái cây', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Thịt', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Nấm', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Khác', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Thịt và hải sản chế biến sẵn', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Hải sản', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Rau củ', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Thực phẩm tươi sống & đông lạnh - Thịt chay', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Bánh quy', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Khoai tây lát', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Sô cô la', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Thức ăn khô', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Các loại đậu sấy khô',
            "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Khác', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Bỏng ngô', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Pudding, thạch & kẹo dẻo', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Các loại rong biển ăn liền', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Các loại hạt sấy khô',
            "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Đồ ăn vặt - Kẹo', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Đậu phụ', "fee": 0.120000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Bơ động vật & thực vật', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Phô mai & bột phô mai', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Bột kem béo', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Trứng', "fee": 0.100000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Kem', "fee": 0.140000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Khác', "fee": 0.120000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Sữa chua', "fee": 0.120000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Yếm', "fee": 0.160000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Bình sữa', "fee": 0.160000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Máy xay cắt thực phẩm',
            "fee": 0.160000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Khác', "fee": 0.160000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Ti giả', "fee": 0.160000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Đồ dùng cho bé', "fee": 0.160000},
        {"category": 'Mẹ & Bé - Phụ kiện cho mẹ - Gối bầu', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Phụ kiện cho mẹ - Khác', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Phụ kiện cho mẹ - Đai hỗ trợ bụng', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe mẹ - Sữa bầu', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe mẹ - Vitamin & Thực phẩm bổ sung cho mẹ', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe mẹ - Kem dưỡng ẩm cho mẹ', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe mẹ - Khác', "fee": 0.150000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng ngủ cho bé - Nệm và chăn ga', "fee": 0.140000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Đồ dùng cho con bú', "fee": 0.155000},
        {"category": 'Mẹ & Bé - Đồ dùng ăn dặm cho bé - Ghế ăn dặm', "fee": 0.155000},
        {"category": 'Thực phẩm và đồ uống - Sữa - trứng - Sữa', "fee": 0.125000},
        {"category": 'Mẹ & Bé - Tã & bô em bé - Bệ thu nhỏ bồn cầu & Bô vệ sinh', "fee": 0.130000},
        {"category": 'Mẹ & Bé - Bộ & Gói quà tặng', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Địu em bé', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Phụ kiện ghế ngồi ô tô & xe máy', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Dây & Đai dắt trẻ', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Túi đựng bỉm sữa', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Khác', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng du lịch cho bé - Phụ kiện xe đẩy', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Chăm sóc răng miệng cho bé', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Chăm sóc da cho bé', "fee": 0.105000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Vitamin & Thực phẩm bổ sung', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Chăm sóc mũi cho bé', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Khác', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Chăm sóc sức khỏe bé - Chống nắng cho bé', "fee": 0.145000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Nước hoa cho bé', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Bộ chăm sóc trẻ sơ sinh', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Giặt xả quần áo trẻ em', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Áo choàng tắm, Khăn tắm & Khăn mặt', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Dụng cụ tắm & Phụ kiện', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Chậu tắm & Ghế tắm', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Sản phẩm tắm & gội cho bé', "fee": 0.105000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Khác',
            "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Nón tắm', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Đồ dùng phòng tắm & Chăm sóc cơ thể bé - Khăn lau', "fee": 0.135000},
        {"category": 'Mẹ & Bé - Tã & bô em bé - Bộ lót thay tã', "fee": 0.120000},
        {"category": 'Mẹ & Bé - Tã & bô em bé - Tã vải & Phụ kiện', "fee": 0.120000},
        {"category": 'Mẹ & Bé - Tã & bô em bé - Tã dùng một lần', "fee": 0.120000},
        {"category": 'Mẹ & Bé - Tã & bô em bé - Khác', "fee": 0.120000},
        {"category": 'Mẹ & Bé - Sữa công thức & Thực phẩm cho bé - Cháo, Thực phẩm xay nhuyễn & Ngũ cốc', "fee": 0.110000},
        {"category": 'Mẹ & Bé - Sữa công thức & Thực phẩm cho bé - Đồ ăn nhẹ cho bé', "fee": 0.110000},
        {"category": 'Mẹ & Bé - Sữa công thức & Thực phẩm cho bé - Sữa công thức', "fee": 0.110000},
        {"category": 'Mẹ & Bé - Sữa công thức & Thực phẩm cho bé - Khác', "fee": 0.110000},
        {"category": 'Mẹ & Bé - Sữa công thức & Thực phẩm cho bé - Sữa pha sẵn',
            "fee": 0.115000},
        {"category": 'Thực phẩm và đồ uống - Đồ làm bánh - Bột mì', "fee": 0.130000},
        {"category": 'Thực phẩm và đồ uống - Bộ quà tặng', "fee": 0.130000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Ăng-ten thu phát sóng',
            "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Bạt phủ', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Nẹp viền', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Rãnh thoát nước mưa', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Còi & Phụ kiện', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Phụ kiện biển số', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Gương và phụ kiện', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Tấm chắn bùn', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Khác', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Nẹp cửa chống trầy', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện ngoại thất ô tô - Hình dán, logo, huy hiệu', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Hệ thống loa', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Camera hành trình & Camera lùi', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Nệm giường ô tô', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Thảm & Đệm lót', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - HUD, Đồng hồ tốc độ, Đồng hồ số', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Khóa và thiết bị chống trộm', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Thiết bị định vị và Hệ thống hình ảnh/âm thanh', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Dụng cụ chứa', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Khác', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Chân ga và Cần số', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Nước hoa, Nước hoa khử mùi, Thiết bị lọc không khí', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Giá đỡ điện thoại', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Gối tựa đầu & lưng', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Ghế & bọc ghế', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Vô lăng & Bọc vô lăng', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Tấm che nắng và Thảm Taplo', "fee": 0.160000},
        {"category": 'Ô tô - Phụ kiện nội thất ô tô - Cốc sạc USB, Thiết bị thu phát FM & Bluetooth', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Vòng bi & con dấu', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Dây chuyền động', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống khung xe và giảm sóc', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống phanh', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống dẫn động', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Thiết bị điện tử', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Bộ phận động cơ', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống khí xả', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống xử lý nhiên liệu', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Khác', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Bộ tản nhiệt, Làm mát động cơ & Kiểm soát nhiệt', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Hệ thống giảm xóc', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Lốp xe & Phụ kiện', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Bánh xe, Vành & Phụ kiện', "fee": 0.160000},
        {"category": 'Ô tô - Phụ tùng ô tô - Cần gạt nước & vòng đệm kính chắn gió', "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Rửa kính & Chất chống bám nước', "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Chăm sóc nội thất', "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Khác', "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Đánh bóng, sơn phủ & chất làm kín',
            "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Chăm sóc lốp & vành', "fee": 0.160000},
        {"category": 'Ô tô - Chăm sóc ô tô - Dung dịch tẩy rửa', "fee": 0.160000},
        {"category": 'Ô tô - Móc chìa khóa và Bọc chìa ô tô', "fee": 0.160000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Chất chống đông & chất làm mát', "fee": 0.150000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Dầu máy', "fee": 0.150000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Phụ gia', "fee": 0.150000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Mỡ & Chất bôi trơn', "fee": 0.150000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Dầu', "fee": 0.150000},
        {"category": 'Ô tô - Dầu nhớt và phụ gia ô tô - Khác', "fee": 0.150000},
        {"category": 'Ô tô - Dịch vụ cho xe', "fee": 0.150000},
        {"category": 'Ô tô - Dụng cụ sửa chữa ô tô - Khác', "fee": 0.160000},
        {"category": 'Ô tô - Dụng cụ sửa chữa ô tô - Dụng cụ Kiểm tra, chẩn đoán & sửa chữa', "fee": 0.160000},
        {"category": 'Ô tô - Dụng cụ sửa chữa ô tô - Máy đo áp suất lốp', "fee": 0.160000},
        {"category": 'Ô tô - Ô tô', "fee": 0.035000},
        {"category": 'Ô tô - Khác', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Văn Học Hành Động, Tội Phạm & Kinh Dị', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Người Lớn', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Nông - Lâm - Ngư Nghiệp', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Nghệ thuật, Thiết kế & Nhiếp ảnh', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Nói', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Vải', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Tiểu Sử - Hồi Ký', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Kinh Tế - Kinh Doanh', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Hướng Nghiệp & Phát Triển Bản Thân', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Thiếu Nhi', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Văn Học Kinh Điển', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Truyện Tranh', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Công Nghệ Thông Tin', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Giáo Dục', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Văn Học Giả Tưởng', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Sức Khỏe, Rèn Luyện & Ăn Kiêng', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Lịch Sử - Văn Hóa', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Sở Thích Cá Nhân', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Chiêm Tinh', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Học Ngoại Ngữ & Từ Điển', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Văn Học LGBTQ+', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Light Novels', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Y Học', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Âm Nhạc', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Khác', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Gia Đình', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Chính Trị - Pháp Lý & Khoa Học', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Tâm Lý Học', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Dạy Nấu Ăn', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Tôn giáo & Triết học', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Văn Học Lãng Mạn', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Khoa Học - Toán Học', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Hình Dán & Tô Màu', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Sách - Sách Du Lịch - Du Ký', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - E-Books', "fee": 0.140000},
        {"category": 'Sách & Tạp Chí - Tạp Chí & Báo Giấy - Tạp Chí Kinh Tế', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Tạp Chí & Báo Giấy - Tạp Chí Đời Sống',
            "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Tạp Chí & Báo Giấy - Khác', "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Tạp Chí & Báo Giấy - Tạp Chí Tuổi Teen',
            "fee": 0.150000},
        {"category": 'Sách & Tạp Chí - Khác', "fee": 0.140000},
        {"category": 'Sở thích & Sưu tầm - Băng - Đĩa', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Mô hình nhân vật', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Bộ sưu tập hoạt hình truyện tranh', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Tiền xu & tiền giấy sưu tầm', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Bộ sưu tập nhân vật nổi tiếng', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Mô hình mecha/gundam',
            "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Khác', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Bộ sưu tập thể thao', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Tượng tĩnh', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Đá & khoáng vật', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ Sưu Tầm - Mô hình xe', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Đàn Piano & Organ', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Phụ Kiện Âm Nhạc', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Khác', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Nhạc Cụ Gõ', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Nhạc Cụ Dây', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Nhạc Cụ & Phụ Kiện - Sáo, kèn', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Dụng Cụ May Vá', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Khác', "fee": 0.150000},
        {"category": 'Sở thích & Sưu tầm - Album Ảnh', "fee": 0.150000},
        {"category": 'Sở thích & Sưu tầm - Quà Lưu Niệm - Ống tiết kiệm', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Quà Lưu Niệm - Nam Châm', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Quà Lưu Niệm - Quạt Cầm Tay', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Quà Lưu Niệm - Móc khóa', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Quà Lưu Niệm - Khác', "fee": 0.160000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi trứng',
            "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi thẻ bài & boardgame', "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Kendama', "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi ảo thuật', "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Khác', "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi chọc ghẹo', "fee": 0.170000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi điều khiển từ xa', "fee": 0.165000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi rubik',
            "fee": 0.165000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Đồ chơi con xoay', "fee": 0.165000},
        {"category": 'Sở thích & Sưu tầm - Đồ chơi - Giải trí - Yo yo', "fee": 0.165000},
        {"category": 'Sở thích & Sưu tầm - Đĩa Than', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Bông tắm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Kệ để đồ phòng tắm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Bồn tắm', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Tay cầm an toàn',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Nón tắm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Rèm cửa nhà tắm',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Ghế nhà tắm, ghế chống trượt', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Vòi sen & vòi xịt vệ sinh', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Kệ đựng xà phòng', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Bồn cầu, ghế và nắp bồn cầu', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Kệ đựng bàn chải, kệ nhả kem đánh răng', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ dùng phòng tắm - Khăn mặt, khăn tắm, áo choàng tắm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Ga trải giường, vỏ gối', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Chăn, mền', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Gối ôm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Chiếu điều hòa', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Tấm bảo vệ nệm, topper', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Nệm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Mùng/ Màn chống muỗi', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chăn ga gối nệm - Gối', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Nến & đồ đựng nến', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Thảm trải sàn',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Đồng hồ', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Rèm cửa, màn che', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Thảm chùi chân',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Hoa trang trí',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Vỏ bọc nội thất',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Gương', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Khung ảnh & vật trang trí tường', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Khăn trải bàn',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Bình trang trí',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí nhà cửa - Decal, tranh dán tường', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Tô', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Cốc, ly, tách uống nước', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Bộ dao kéo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Lồng bàn', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Bình nước', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Khay, tấm lót bàn ăn',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Dĩa', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Ống hút', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Bộ ấm trà', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bộ đồ bàn ăn - Bình nước & phụ kiện',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đồ thờ cúng, đồ phong thủy', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Giường, khung giường', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Ghế, ghế dài, ghế đẩu', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Tủ bếp', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Đệm ngồi', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Bàn', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Miếng chặn cửa', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Khác', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Kệ & Giá', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Ghế sofa', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Nội thất - Tủ quần áo', "fee": 0.142000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Phân bón', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Trang trí vườn', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Đất trồng', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Dụng cụ làm vườn', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Hệ thống tưới nước', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Máy cắt cỏ, dụng cụ cắt cỏ', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Khác', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Cây cảnh', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Chậu cây', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Làm vườn - Hạt giống & chất hỗ trợ trồng cây', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Túi làm ấm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Chậu, xô & gáo nước', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Chổi', "fee": 0.100000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Chất tẩy rửa', "fee": 0.105000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Bàn chải vệ sinh', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Khăn vệ sinh', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Dây phơi & giá phơi quần áo', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Chổi phủi bụi', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Phụ kiện giặt là', "fee": 0.105000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Cây lau nhà', "fee": 0.100000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Khác', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Thuốc và dụng cụ diệt côn trùng', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Túi nilon & túi rác', "fee": 0.100000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Miếng bọt biển, miếng chà vệ sinh', "fee": 0.100000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Khăn giấy, giấy ướt', "fee": 0.105000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Giấy vệ sinh', "fee": 0.105000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ chăm sóc nhà cửa - Thùng rác', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Chất khử mùi, làm thơm nhà - Chất khử mùi, làm thơm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chất khử mùi, làm thơm nhà - Máy khuếch tán, tạo ẩm & xông tinh dầu', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chất khử mùi, làm thơm nhà - Tinh dầu thơm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Chất khử mùi, làm thơm nhà - Khác',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Kệ sách để bàn', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Mắc áo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Móc treo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Hộp đựng trang sức', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Túi giặt, giỏ đựng quần áo', "fee": 0.145000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Kệ giày, hộp giày',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Hộp đựng, giỏ đựng đồ', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Hộp khăn giấy', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Sắp xếp nhà cửa - Sắp xếp tủ quần áo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Giấy bạc', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Tạp dề & găng tay nấu nướng', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dụng cụ nướng & trang trí bánh', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dụng cụ mở hộp', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Thớt', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Màng bọc thực phẩm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Hộp đựng thực phẩm', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Bàn nạo, dụng cụ bào, cắt', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Lò nướng & phụ kiện', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Kệ để đồ nhà bếp',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Cân nhà bếp', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dao & kéo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Bật lửa, diêm và mồi lửa', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Measuring Glasses & Spoons', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Chảo', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Nồi', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dụng cụ hút chân không', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Cây vét bột & đồ gắp thức ăn', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dụng cụ lọc', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Dụng cụ pha trà, cà phê', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ nhà bếp - Phới đánh trứng',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Đèn', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Phông nền, biểu ngữ', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Bong bóng', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Thiệp', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Chén, đĩa dùng một lần', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Khác', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Mũ, mặt nạ dự tiệc', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Băng đeo chéo',
            "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Trang trí tiệc tùng - Kẹp gỗ', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Bảo hộ gia đình - Khóa, ổ khóa', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bảo hộ gia đình - Thiết bị chữa cháy', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bảo hộ gia đình - Khác', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Bảo hộ gia đình - Két sắt', "fee": 0.130000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Máy bơm khí & phụ kiện', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Vật liệu xây dựng', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Cửa & cửa sổ', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Keo & chất kết chính công nghiệp', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Thang',
            "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Khác',
            "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Găng tay, kính bảo hộ & mặt nạ', "fee": 0.150000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Mái & sàn', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Mái hiên, bạt phủ', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Chậu rửa & vòi nước', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Dụng cụ', "fee": 0.160000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Xe đẩy', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Sơn & chất chống thấm tường', "fee": 0.140000},
        {"category": 'Nhà cửa & Đời sống - Dụng cụ & Thiết bị tiện ích - Máy bơm nước & phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Thùng chứa đồ', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Lót sàn', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Bạt phủ', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Khóa và thiết bị chống trộm', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Gương và phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Tấm chắn bùn', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Khác', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Giá đỡ điện thoại', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Ghế & bọc ghế', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Đồng hồ đo', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ kiện xe máy - Hình dán, logo, huy hiệu', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Mũ bảo hiểm & Phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Pin & Phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống khung xe', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống phanh', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Dây cáp & Ống', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống dẫn động', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống khí xả', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống xử lý nhiên liệu', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Còi & Phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Bộ phận đánh lửa & động cơ', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Đèn', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Khác', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Hệ thống giảm xóc', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Lốp xe & Phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Phụ tùng xe máy - Bánh xe, Vành & Phụ kiện', "fee": 0.160000},
        {"category": 'Mô tô, xe máy - Mô tô, xe máy', "fee": 0.015000},
        {"category": 'Mô tô, xe máy - Khác', "fee": 0.150000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Sơn Acrylic', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Vải & Giá Vẽ', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Bút Chì Màu', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Bút Màu & Phấn Màu', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Sơn Dầu', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Khác', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Cọ Vẽ', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Bảng Màu', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Sổ vẽ phác thảo', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Họa cụ - Màu Nước', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Xốp Chống Sốc', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Hộp Carton', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Túi Quà Tặng', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Hộp Quà Tặng', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Giấy Gói Quà', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Khác', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Quà Tặng - Giấy Gói - Ruy Băng', "fee": 0.110000},
        {"category": 'Văn Phòng Phẩm - Thư Tín - Phong Bì & Bao Lì Xì', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thư Tín - Khác', "fee": 0.160000},
        {"category": 'Văn Phòng Phẩm - Thư Tín - Bưu Thiếp', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thư Tín - Tem Các Loại', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Giấy Mỹ Thuật', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Bọc Sách', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Đánh Dấu Trang', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Nhãn Dán Các Loại',
            "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Ruột Sổ', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Giấy Ghi Chú', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Tập, Vở Các Loại',
            "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Khác', "fee": 0.160000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Giấy In', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Sổ & Giấy Các Loại - Giấy Nhiệt', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Khác', "fee": 0.160000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Máy tính cầm tay',
            "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Lịch', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Kẹp & Ghim Bấm', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Dụng Cụ Lưu Trữ Giấy Tờ', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Hồ Dán', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Máy Đục Lỗ', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Mực Đóng Dấu', "fee": 0.120000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Máy In Nhãn', "fee": 0.120000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Dây Đeo Thẻ & Thẻ Tên', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Khác', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Dao Rọc Giấy & Máy Cắt Giấy', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Hộp Bút', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Thước Các Loại & Giấy Nến', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Kéo', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Gọt bút chì', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Đồ Bấm Kim và Kim Bấm', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Dây & Băng Keo Dán', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Thiết Bị Trường Học - Bảng Viết & Giá Treo Bảng', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Dụng Cụ Tẩy Xóa', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Bút Dạ Quang', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Bút Lông Màu', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Khác', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Bút Chì', "fee": 0.130000},
        {"category": 'Văn Phòng Phẩm - Bút Các Loại - Bút & Mực', "fee": 0.130000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Dầu gội xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Tấm lót / Miếng đệm', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Chất xử lý bề mặt', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Máy đánh bóng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Chăm sóc lốp & mâm khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Sáp xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Máy hút bụi', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Chất làm sáng bóng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Chất tẩy dầu mỡ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Nước hoa xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Chăm sóc xe cơ giới - Khăn lau', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dịch vụ & lắp đặt xe', "fee": 0.150000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Kích nâng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Thiết bị đo lường', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Cờ lê', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Tời kéo', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Dụng cụ dùng pin', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Máy nén khí', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Thiết bị chẩn đoán quét lỗi', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Dụng cụ sửa chữa xe - Máy tháo vỏ lốp', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Bánh xe máy', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Mâm xe ô tô', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Bánh xe tải', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Ruột xe',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe máy', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe nông nghiệp', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp ô tô', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe máy', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe tải', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe địa hình', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Lốp và mâm xe - Lốp xe công nghiệp', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Ô tô', "fee": 0.035000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Ốp hốc bánh', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Ốp / Bọc', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Móc kéo / Giá kéo', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Phụ kiện cửa sau', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Tấm chắn bùn', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Giá đỡ / Kệ chở hàng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Miếng độn bánh xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Tấm hứng gió', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Chụp bánh xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Độ xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Camera lùi & cảm biến đỗ xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện ngoại thất ô tô - Bệ để chân', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Móc chìa khóa và bao da chìa', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Âm thanh ô tô', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Móc khóa & bao da', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Sạc điện thoại & giá đỡ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Bọc ghế', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Rèm che nắng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Cốc để đồ & hộc tổ chức', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Bọc vô lăng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Sạc điện thoại và giá gắn', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Cốc để đồ & hộc tổ chức', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Thiết bị phát bluetooth', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Thảm lót sàn', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Camera hành trình', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện nội thất ô tô - Thiết bị định vị GPS', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Quần áo và giày bảo hộ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Túi yên phụ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Ốp / Bọc', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Kính che mũ bảo hiểm', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Ba lô',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Camera hành trình gắn mũ bảo hiểm', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Ốc chống đổ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Hộp / Ốp lưng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Giá điện thoại', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Decal & Biểu tượng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Mặt đồng hồ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Mũ bảo hiểm', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Mặt đồng hồ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Ốc chống trượt động cơ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Gù tay lái', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Decal & biểu tượng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Khác',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Thiết bị liên lạc', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ kiện xe máy - Kính chắn gió', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Thân xe',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hệ thống chiếu sáng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hộp số',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Phanh',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hệ thống phun nhiên liệu', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Kính', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Động cơ',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hệ thống treo và lái', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Bộ phận bên ngoài', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Bộ phận bên trong', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hệ thống đánh lửa', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Hệ thống điện', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Khác', "fee": 0.150000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Phụ gia & dầu bôi trơn', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Điều hòa không khí', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Lọc', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Khí CNG',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng ô tô - Ống xả',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Động cơ', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Lọc',
            "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Ống xả và giảm thanh', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Hộp số', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Gương chiếu hậu', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Khung gầm', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Hệ thống chiếu sáng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Hệ thống đánh lửa', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Phụ gia & dầu nhờn', "fee": 0.150000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Khác',
            "fee": 0.150000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Phụ tùng xe máy - Ắc quy', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Chuông báo động & phụ kiện', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Chìa khóa điều khiển từ xa', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Khóa cửa điện', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Chuông báo động & phụ kiện', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Khóa', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Bu lông bánh xe', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Thiết bị an toàn xe cơ giới - Khác', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Xe hạng nặng và tàu thuyền - Phụ tùng tàu thuyền', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Xe hạng nặng và tàu thuyền - Phụ kiện xe hạng nặng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Xe hạng nặng và tàu thuyền - Phụ kiện tàu thuyền', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Xe hạng nặng và tàu thuyền - Phụ tùng xe hạng nặng', "fee": 0.160000},
        {"category": 'Phụ tùng & Phụ kiện xe cơ giới - Xe máy', "fee": 0.015000},
    ])

    st.markdown("""
    <style>
    /* ---------- HEADER ---------- */
    .app-header {
        display:flex;
        flex-direction:column;
        align-items:center;
        gap:10px;
        margin-bottom:28px;
    }

    .app-title-sp {
        font-size: 48px;
        font-weight: 900;
        margin: 0;

        background: linear-gradient(
            90deg,
            #ff6a00,   /* Shopee orange */
            #ee4d2d    /* Shopee red-orange */
        );

        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }


    .app-subtitle {
        display:inline-flex;
        align-items:center;
        gap:8px;
        background:#f1f5f9;
        padding:6px 16px;
        border-radius:999px;
        font-size:13px;
        color:#475569;
        font-weight:500;
    }

    /* ---------- BADGE ---------- */
    .badge {
        display:inline-block;
        margin-top:10px;
        padding:4px 12px;
        border-radius:999px;
        font-size:12px;
        font-weight:700;
    }

    .badge-normal {
        background:#e0f2fe;
        color:#0369a1;
    }

    .badge-mall {
        background:#ffe4e6;
        color:#be123c;
    }

    /* ---------- FEE ---------- */
    .fee-highlight {
        margin-top:10px;
        background:#f8fafc;
        border:1px dashed #cbd5e1;
        padding:10px 12px;
        border-radius:12px;
        font-size:13px;
        color:#334155;
    }

    /* ---------- RADIO & SELECT ---------- */
    div[data-baseweb="radio"] label {
        font-size:14px;
        font-weight:500;
    }

    div[data-baseweb="select"] > div {
        border-radius:12px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ======================
    # HEADER
    # ======================
    st.markdown("""
    <style>
    .shop-card {
        border-radius: 16px;
        padding: 18px;
        cursor: pointer;
        border: 2px solid transparent;
        background: #f8fafc;
        transition: all 0.25s ease;
        height: 100%;
    }

    .shop-card:hover {
        transform: translateY(-2px);
        background: #f1f5f9;
    }

    .shop-card.active-normal {
        border-color: #ff0050;
        background: #fff1f5;
    }

    .shop-card.active-mall {
        border-color: #2563eb;
        background: #eff6ff;
    }

    .shop-title {
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 4px;
    }

    .shop-desc {
        font-size: 13px;
        color: #64748b;
    }

    .shop-badge {
        display: inline-block;
        margin-top: 10px;
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 600;
    }

    .badge-normal {
        background: #ff0050;
        color: white;
    }

    .badge-mall {
        background: #2563eb;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="app-header">
        <div class="app-title-sp">Shopee Profit Calculator</div>
        <div class="app-subtitle">📊 Công cụ tính lợi nhuận Shopee Shop</div>
    </div>
    """, unsafe_allow_html=True)
    # ======================
    # INPUT SECTION
    # ======================
    st.markdown('<div class="section-title">📦 Ngành hàng</div>',
                unsafe_allow_html=True)
    st.write("")

    selected_category = st.selectbox(
        label="Chọn ngành hàng",
        options=categories_sp,
        index=0,
        label_visibility="collapsed"
    )

    fee_rate_sp = categories_sp.loc[
        categories_sp["category"] == selected_category, "fee"
    ].values[0]

    st.markdown(
        f"""
        <div class="fee-highlight">
            💰 Phí nền tảng: <b>{fee_rate_sp*100:.2f}%</b>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <style>
    /* ===== TITLE ===== */
    .price-title {
        font-size: 24px;
        font-weight: 700;
        color: #111827;
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 4px;
    }

    /* ===== HINT ===== */
    .price-hint {
        font-size: 12px;
        color: #6b7280;
        margin-bottom: 10px;
    }

    /* ===== NUMBER INPUT STYLE ===== */
    div[data-baseweb="input"] {
        border-radius: 14px !important;
        border: 1px solid #e5e7eb !important;
        background: #ffffff !important;
        box-shadow: inset 0 1px 2px rgba(0,0,0,0.04);
    }

    /* Focus */
    div[data-baseweb="input"]:focus-within {
        border-color: #ff0050 !important;
        box-shadow: 0 0 0 3px rgba(255,0,80,0.15) !important;
    }

    /* Input text */
    input[type="number"] {
        font-size: 16px !important;
        font-weight: 700 !important;
        color: #111827 !important;
        padding: 10px 12px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
    <div class="">
        <div class="price-title">💸 Giá nhập</div>
        <div class="price-hint">Chi phí nhập 1 sản phẩm</div>
    """, unsafe_allow_html=True)

        cost_price_sp = st.number_input(
            "Giá nhập (VNĐ)",
            min_value=0.0,
            value=41000.0,
            step=1000.0,
            label_visibility="collapsed"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("""
    <div class="">
        <div class="price-title">🏷️ Giá bán</div>
        <div class="price-hint">Giá niêm yết trên TikTok</div>
    """, unsafe_allow_html=True)

        sell_price_sp = st.number_input(
            "Giá bán (VNĐ)",
            min_value=0.0,
            value=75000.0,
            step=1000.0,
            label_visibility="collapsed"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Thiết lập chi phí</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        affiliate_fee_sp = st.number_input(
            "✏️ Affiliate (%)",
            min_value=0.0,
            max_value=50.0,
            value=7.0,
            step=0.5
        ) / 100

        transaction_fee_rate_sp = st.number_input(
            "Transaction fee (%)",
            min_value=0.0,
            max_value=50.0,
            value=4.91,      # ✅ mặc định 4.91%
            step=0.5
        ) / 100
        voucher_fee_sp = st.number_input(
            "Voucher (VNĐ)",
            min_value=0,
            value=0,
            step=1000
        )

    with c2:

        ads_fee_sp = st.number_input(
            "✏️ Quảng cáo (%)",
            min_value=0.0,
            max_value=50.0,
            value=0.0,
            step=0.5
        ) / 100

        extra_voucher_rate_sp = st.number_input(
            "Voucher Extra (%)",
            min_value=0.0,
            max_value=50.0,
            value=4.0,      # ✅ mặc định 4%
            step=0.5
        ) / 100
        Pi_Ship_fee = st.number_input(
            "Phí Pi Ship (VNĐ)",
            min_value=0,
            value=1620,
            step=500
        )

    with c3:
        packing_fee_sp = st.number_input(
            "✏️ Phí đóng gói (VNĐ)",
            min_value=0,
            value=1500,
            step=500
        )

        HT_fee_sp = st.number_input(
            "Phí hạ tầng (VNĐ)",
            min_value=0,
            value=3000,
            step=500
        )

        tax_fee_sp = st.number_input(
            "Thuế (%)",
            min_value=0.0,
            max_value=20.0,
            value=1.5,
            step=0.1
        ) / 100

    # ======================
    # CALCULATION
    # ======================
    platform_fee_sp = sell_price_sp * fee_rate_sp
    affiliate_cost_sp = sell_price_sp * affiliate_fee_sp
    ads_cost_sp = sell_price_sp * ads_fee_sp
    tax_cost_sp = sell_price_sp * tax_fee_sp
    extra_voucher_sp = sell_price_sp * extra_voucher_rate_sp
    transaction_fee_sp = sell_price_sp * transaction_fee_rate_sp

    total_fee = (
        platform_fee_sp
        + affiliate_cost_sp
        + ads_cost_sp
        + tax_cost_sp
        + voucher_fee_sp
        + extra_voucher_sp
        + transaction_fee_sp
        + packing_fee_sp
        + HT_fee_sp
        + Pi_Ship_fee
    )

    profit_sp = sell_price_sp - cost_price_sp - total_fee
    margin_sp = profit_sp / sell_price_sp if sell_price_sp > 0 else 0

    # ======================
    # RESULT CARDS
    # ======================
    st.markdown('<div class="section-title">Kết quả</div>',
                unsafe_allow_html=True)
    r1, r2, r3 = st.columns(3)
    profit_class = "profit-positive" if profit_sp >= 0 else "profit-negative"

    # --- LỢI NHUẬN ---
    r1.markdown(f"""
    <div class="result-card card-profit">
        <div class="result-header">
            <div class="result-title">Lợi nhuận</div>
            <div class="result-icon">💰</div>
        </div>
        <div class="result-value {profit_class}">
            {profit_sp:,.0f} VNĐ
        </div>
        <div class="sub-note">
            Sau tất cả chi phí
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- BIÊN LỢI NHUẬN ---
    r2.markdown(f"""
    <div class="result-card card-margin">
        <div class="result-header">
            <div class="result-title">Biên lợi nhuận</div>
            <div class="result-icon">📈</div>
        </div>
        <div class="result-value margin-color">
            {margin_sp:.2%}
        </div>
        <div class="sub-note">
            Lợi nhuận / Giá bán
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- TỔNG CHI PHÍ ---
    r3.markdown(f"""
    <div class="result-card card-cost">
        <div class="result-header">
            <div class="result-title">Tổng chi phí</div>
            <div class="result-icon">🧾</div>
        </div>
        <div class="result-value cost-color">
            {total_fee:,.0f} VNĐ
        </div>
        <div class="sub-note">
            Phí + Thuế + Voucher
        </div>
    </div>
    """, unsafe_allow_html=True)
    # ======================
    # DETAIL TABLE
    # ======================
    st.write("")
    st.markdown('<div class="section-title">Chi tiết chi phí</div>',
                unsafe_allow_html=True)

    fee_table = pd.DataFrame({
        "Loại phí": [
            "Phí nền tảng",
            "Phí giao dịch",
            "Affiliate",
            "Quảng cáo",
            "Voucher",
            "Voucher Extra",
            "Phí hạ tầng",
            "Thuế",
            "Phí Pi Ship",
            "Đóng gói"
        ],
        "Số tiền (VNĐ)": [
            platform_fee_sp,
            transaction_fee_sp,
            affiliate_cost_sp,
            ads_cost_sp,
            voucher_fee_sp,
            extra_voucher_sp,
            HT_fee_sp,
            tax_cost_sp,
            Pi_Ship_fee,
            packing_fee_sp,
        ]
    })

    st.dataframe(
        fee_table.style.format({"Số tiền (VNĐ)": "{:,.0f}"}),
        width="stretch"
    )


