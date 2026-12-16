import streamlit as st
from supabase import create_client
import uuid
import pandas as pd
import math

# ==========================================
# KONFIGURASI WEBSITE
# ==========================================

st.set_page_config(
    page_title="SI-PRO IKM",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# KONEKSI SUPABASE
# ==========================================

@st.cache_resource
def init_supabase():
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"]
    )

supabase = init_supabase()

# ==========================================
# SESSION STATE
# ==========================================

if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "beranda"

# ==========================================
# DESAIN WEBSITE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F7F9F4;
    color: #263B2D;
}

h1, h2, h3 {
    color: #245D3A !important;
}

.hero {
    background: linear-gradient(135deg, #E4F0E3, #F1F6E9);
    padding: 40px 30px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    font-size: 18px;
    color: #526653;
}

.feature, .form-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #DCE8D8;
}

.feature {
    min-height: 150px;
}

.feature h3 {
    font-size: 19px;
}

.feature p {
    color: #58685C;
    font-size: 15px;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #347A49;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px;
    font-size: 16px;
    font-weight: 600;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #245D3A;
    color: white;
}

input {
    border-radius: 8px !important;
}

/* Memperjelas tulisan label pada form register dan login */
.stTextInput label,
.stTextInput label p {
    color: #245D3A !important;
    font-weight: 600 !important;
}

.stTextInput input {
    color: #263B2D !important;
    background-color: #FFFFFF !important;
}

.stTextInput input::placeholder {
    color: #7A877D !important;
    opacity: 1 !important;
}

/* Warna tulisan sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF2E7 !important;
}

[data-testid="stSidebar"] * {
    color: #263B2D !important;
}

/* Tulisan pilihan menu */
[data-testid="stSidebar"] label {
    color: #245D3A !important;
    font-weight: 600 !important;
}

/* Menu yang sedang dipilih */
[data-testid="stSidebar"] [aria-checked="true"] p {
    color: #245D3A !important;
    font-weight: 700 !important;
}

/* Memperbaiki warna teks seluruh halaman */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stMarkdown,
.stMarkdown p {
    color: #263B2D;
}

/* Judul dan subjudul */
h1, h2, h3, h4, h5, h6 {
    color: #245D3A !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF2E7 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {
    color: #263B2D !important;
}

/* Radio menu sidebar */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #245D3A !important;
}

/* Input angka dan tanggal */
.stNumberInput input,
.stDateInput input,
.stSelectbox div,
.stTextArea textarea {
    color: #263B2D !important;
    background-color: #FFFFFF !important;
}

/* Tabel */
[data-testid="stDataFrame"] {
    color: #263B2D !important;
}

/* Tombol tetap putih di atas hijau */
div.stButton > button,
div.stFormSubmitButton > button {
    color: #FFFFFF !important;
}

/* Warna angka pada kartu ringkasan dashboard */
[data-testid="stMetricValue"] {
    color: #245D3A !important;
}

/* Warna label Total Menu, Total Produksi, dll. */
[data-testid="stMetricLabel"] {
    color: #526653 !important;
}

/* Warna teks tambahan pada metric */
[data-testid="stMetricDelta"] {
    color: #347A49 !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# FUNGSI LOGIN
# ==========================================

def login(username, password):
    try:
        email_internal = username.strip().lower() + "@sipro-ikm.local"

        result = supabase.auth.sign_in_with_password({
            "email": email_internal,
            "password": password
        })

        st.session_state.user = result.user
        st.session_state.page = "dashboard"
        st.rerun()

    except Exception:
        st.error("Username atau password salah.")

# ==========================================
# FUNGSI REGISTRASI
# ==========================================

def register(username, password, owner_name, business_name):
    try:
        email_internal = username.strip().lower() + "@sipro-ikm.local"

        result = supabase.auth.sign_up({
            "email": email_internal,
            "password": password,
            "options": {
                "data": {
                    "username": username.strip(),
                    "owner_name": owner_name.strip(),
                    "business_name": business_name.strip()
                }
            }
        })

        if result.user:
            st.success("Pendaftaran berhasil! Silakan login.")
            st.session_state.page = "login"
            st.rerun()
        else:
            st.error("Pendaftaran belum berhasil.")

    except Exception as e:
        st.error("Pendaftaran gagal. Username mungkin sudah digunakan.")
        st.caption(str(e))

# ==========================================
# HALAMAN BERANDA
# ==========================================

if st.session_state.user is None and st.session_state.page == "beranda":

    st.markdown("""
    <div class="hero">
        <div style="font-size:55px;">🌿</div>
        <h1>SI-PRO IKM</h1>
        <p>Sistem Pendukung Keputusan Produksi</p>
        <p>
            Bantu usaha Anda menentukan jumlah produksi
            berdasarkan data penjualan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Selamat Datang!")

    st.write(
        "SI-PRO IKM merupakan aplikasi yang membantu "
        "pelaku usaha kecil dan menengah dalam merencanakan "
        "jumlah produksi berdasarkan riwayat penjualan."
    )

    st.markdown("## Fitur Utama")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature">
            <h3>📊 Analisis Penjualan</h3>
            <p>Melihat perkembangan dan pola penjualan produk.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature">
            <h3>🍽️ Manajemen Menu</h3>
            <p>Mengelola berbagai produk yang dijual oleh usaha.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature">
            <h3>💡 Rekomendasi Produksi</h3>
            <p>Membantu menentukan jumlah produksi berdasarkan data historis.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        if st.button("Masuk ke Akun", use_container_width=True):
            st.session_state.page = "login"
            st.rerun()

        if st.button("Daftar Akun Baru", use_container_width=True):
            st.session_state.page = "register"
            st.rerun()

# ==========================================
# HALAMAN LOGIN
# ==========================================

elif st.session_state.page == "login":

    st.markdown("<div class='hero'><h1>🌿 SI-PRO IKM</h1><p>Masuk ke akun usaha Anda</p></div>", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.5, 1])

    with col:
        st.markdown("### Login")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            submit = st.form_submit_button("Login", use_container_width=True)

            if submit:
                if username and password:
                    login(username, password)
                else:
                    st.warning("Isi username dan password terlebih dahulu.")

        if st.button("Belum punya akun? Daftar"):
            st.session_state.page = "register"
            st.rerun()

        if st.button("← Kembali ke Beranda"):
            st.session_state.page = "beranda"
            st.rerun()

# ==========================================
# HALAMAN REGISTER
# ==========================================

elif st.session_state.page == "register":

    st.markdown("<div class='hero'><h1>🌿 SI-PRO IKM</h1><p>Buat akun usaha baru</p></div>", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.5, 1])

    with col:
        st.markdown("### Registrasi")

        with st.form("register_form"):
            username = st.text_input("Username")
            owner_name = st.text_input("Nama Pemilik Usaha")
            business_name = st.text_input("Nama Usaha")
            password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Konfirmasi Password", type="password")

            submit = st.form_submit_button("Daftar Sekarang", use_container_width=True)

            if submit:
                if not all([username, owner_name, business_name, password, confirm_password]):
                    st.warning("Semua kolom wajib diisi.")
                elif len(username.strip()) < 3:
                    st.warning("Username minimal 3 karakter.")
                elif len(password) < 8:
                    st.warning("Password minimal 8 karakter.")
                elif password != confirm_password:
                    st.error("Konfirmasi password tidak sama.")
                else:
                    register(username, password, owner_name, business_name)

        if st.button("Sudah punya akun? Login"):
            st.session_state.page = "login"
            st.rerun()

        if st.button("← Kembali ke Beranda"):
            st.session_state.page = "beranda"
            st.rerun()


# ==========================================
# DASHBOARD DAN MENU UTAMA
# ==========================================

else:

    user_id = st.session_state.user.id

    # Ambil profil usaha
    try:
        profile = (
            supabase.table("profiles")
            .select("*")
            .eq("id", user_id)
            .single()
            .execute()
        ).data

        owner_name = profile["owner_name"]
        business_name = profile["business_name"]

    except Exception as e:
        st.error("Profil usaha belum dapat ditampilkan.")
        st.caption(str(e))
        st.stop()

    # MENU NAVIGASI
    st.sidebar.markdown("## 🌿 SI-PRO IKM")
    st.sidebar.caption(business_name)

    menu_aktif = st.sidebar.radio(
        "MENU UTAMA",
        [
            "Dashboard",
            "Manajemen Menu",
            "Input Data",
            "Analisis",
            "Rekomendasi Produksi",
            "Riwayat",
            "Profil Usaha"
        ],
        key="menu_aktif"
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("Logout", use_container_width=True):
        try:
            supabase.auth.sign_out()
        finally:
            st.session_state.user = None
            st.session_state.page = "beranda"
            st.session_state.pop("menu_aktif", None)
            st.rerun()

    # ==========================================
    # HALAMAN DASHBOARD
    # ==========================================

    if menu_aktif == "Dashboard":

        st.markdown("""
        <div class="hero">
            <div style="font-size:45px;">🌿</div>
            <h1>Dashboard SI-PRO IKM</h1>
            <p>Sistem Pendukung Keputusan Produksi</p>
        </div>
        """, unsafe_allow_html=True)

        st.title(f"Selamat datang, {owner_name}!")
        st.write(f"Usaha: **{business_name}**")

        try:
            menus = (
                supabase.table("menus")
                .select("id, menu_name")
                .eq("user_id", user_id)
                .eq("is_active", True)
                .execute()
            ).data or []

            records = (
                supabase.table("daily_records")
                .select("production_qty, sold_qty, leftover_qty")
                .eq("user_id", user_id)
                .execute()
            ).data or []

            total_menu = len(menus)
            total_produksi = sum(
                int(r["production_qty"] or 0) for r in records
            )
            total_terjual = sum(
                int(r["sold_qty"] or 0) for r in records
            )
            total_sisa = sum(
                int(r["leftover_qty"] or 0) for r in records
            )

            st.markdown("### Ringkasan Usaha")

            col1, col2 = st.columns(2)
            col3, col4 = st.columns(2)

            col1.metric("Total Menu", f"{total_menu} menu")
            col2.metric("Total Produksi", f"{total_produksi:,} porsi")
            col3.metric("Total Terjual", f"{total_terjual:,} porsi")
            col4.metric("Total Sisa", f"{total_sisa:,} porsi")

            st.markdown("---")
            st.markdown("### Informasi")

            if total_menu == 0:
                st.info(
                    "Belum ada menu usaha. Silakan tambahkan menu "
                    "melalui halaman Manajemen Menu."
                )
            elif len(records) == 0:
                st.info(
                    "Belum ada catatan penjualan. "
                    "Silakan isi data melalui halaman Input Data."
                )
            else:
                st.success(
                    "Data usaha berhasil dimuat. "
                    "Silakan gunakan menu di sebelah kiri "
                    "untuk mengelola usaha."
                )

        except Exception as e:
            st.error("Data dashboard gagal dimuat.")
            st.caption(str(e))

   
    # ==========================================
    # HALAMAN MANAJEMEN MENU
    # ==========================================

    elif menu_aktif == "Manajemen Menu":

        st.title("🍽️ Manajemen Menu")
        st.write("Kelola daftar makanan dan minuman usaha Anda.")

        with st.expander("➕ Tambahkan Menu Baru", expanded=True):

            with st.form("tambah_menu_form"):
                nama_menu = st.text_input("Nama Menu")
                harga_menu = st.number_input(
                    "Harga Jual (Rp)",
                    min_value=0,
                    step=1000
                )

                simpan_menu = st.form_submit_button(
                    "Simpan Menu",
                    use_container_width=True
                )

                if simpan_menu:
                    if not nama_menu.strip():
                        st.warning("Nama menu wajib diisi.")
                    else:
                        try:
                            supabase.table("menus").insert({
                                "user_id": user_id,
                                "menu_name": nama_menu.strip(),
                                "selling_price": harga_menu,
                                "is_active": True
                            }).execute()

                            st.success("Menu berhasil ditambahkan.")
                            st.rerun()

                        except Exception as e:
                            st.error("Gagal menambahkan menu.")
                            st.caption(str(e))

        st.markdown("---")
        st.subheader("Daftar Menu")

        try:
            daftar_menu = (
                supabase.table("menus")
                .select("*")
                .eq("user_id", user_id)
                .order("created_at", desc=True)
                .execute()
            ).data or []

            if daftar_menu:

                for menu in daftar_menu:

                    with st.container(border=True):

                        col1, col2 = st.columns([3, 1])

                        with col1:
                            st.markdown(f"**{menu['menu_name']}**")
                            st.write(
                                f"Harga: Rp{float(menu['selling_price']):,.0f}"
                            )

                            if menu["is_active"]:
                                st.success("Menu Aktif")
                            else:
                                st.caption("Menu Diarsipkan")

                        with col2:
                            if menu["is_active"]:
                                if st.button(
                                    "Arsipkan",
                                    key=f"arsip_{menu['id']}"
                                ):
                                    supabase.table("menus").update({
                                        "is_active": False
                                    }).eq("id", menu["id"]).eq(
                                        "user_id", user_id
                                    ).execute()

                                    st.rerun()

                            else:
                                if st.button(
                                    "Aktifkan",
                                    key=f"aktif_{menu['id']}"
                                ):
                                    supabase.table("menus").update({
                                        "is_active": True
                                    }).eq("id", menu["id"]).eq(
                                        "user_id", user_id
                                    ).execute()

                                    st.rerun()

                        with st.expander("Edit Menu"):

                            with st.form(f"edit_menu_{menu['id']}"):

                                nama_baru = st.text_input(
                                    "Nama Menu",
                                    value=menu["menu_name"],
                                    key=f"nama_{menu['id']}"
                                )

                                harga_baru = st.number_input(
                                    "Harga Jual (Rp)",
                                    min_value=0,
                                    value=int(float(menu["selling_price"])),
                                    step=1000,
                                    key=f"harga_{menu['id']}"
                                )

                                update_menu = st.form_submit_button(
                                    "Simpan Perubahan"
                                )

                                if update_menu:
                                    if not nama_baru.strip():
                                        st.warning("Nama menu wajib diisi.")
                                    else:
                                        supabase.table("menus").update({
                                            "menu_name": nama_baru.strip(),
                                            "selling_price": harga_baru
                                        }).eq("id", menu["id"]).eq(
                                            "user_id", user_id
                                        ).execute()

                                        st.success("Menu berhasil diperbarui.")
                                        st.rerun()

            else:
                st.info("Belum ada menu. Silakan tambahkan menu baru.")

        except Exception as e:
            st.error("Data menu gagal dimuat.")
            st.caption(str(e))


    # ==========================================
    # HALAMAN INPUT DATA
    # ==========================================
   
    elif menu_aktif == "Input Data":

        st.title("📝 Input Data Produksi dan Penjualan")
        st.write("Masukkan catatan harian untuk setiap menu.")

        try:
            menu_aktif_data = (
                supabase.table("menus")
                .select("*")
                .eq("user_id", user_id)
                .eq("is_active", True)
                .execute()
            ).data or []

            if not menu_aktif_data:
                st.warning("Tambahkan menu terlebih dahulu di Manajemen Menu.")
            else:

                pilihan_menu = {
                    m["menu_name"]: m for m in menu_aktif_data
                }

                with st.form("input_data_form"):

                    tanggal = st.date_input("Tanggal Penjualan")

                    nama_pilihan = st.selectbox(
                        "Pilih Menu",
                        list(pilihan_menu.keys())
                    )

                    produksi = st.number_input(
                        "Jumlah Produksi Baru (porsi)",
                        min_value=0,
                        step=1
                    )

                    harga = st.number_input(
                        "Harga Jual per Porsi (Rp)",
                        min_value=0,
                        value=int(float(pilihan_menu[nama_pilihan]["selling_price"])),
                        step=1000
                    )

                    biaya = st.number_input(
                        "Total Biaya Produksi Baru (Rp)",
                        min_value=0,
                        step=1000
                    )

                    terjual = st.number_input(
                        "Jumlah Terjual Hari Ini (porsi)",
                        min_value=0,
                        step=1
                    )

                    simpan_data = st.form_submit_button(
                        "Simpan Data",
                        use_container_width=True
                    )

                    if simpan_data:

                        try:
                            menu_id = pilihan_menu[nama_pilihan]["id"]

                            # Ambil sisa hari sebelumnya
                            data_sebelumnya = (
                                supabase.table("daily_records")
                                .select("leftover_qty")
                                .eq("user_id", user_id)
                                .eq("menu_id", menu_id)
                                .lt("record_date", str(tanggal))
                                .order("record_date", desc=True)
                                .limit(1)
                                .execute()
                            ).data or []

                            sisa_kemarin = (
                                int(data_sebelumnya[0]["leftover_qty"])
                                if data_sebelumnya else 0
                            )

                            total_stok = produksi + sisa_kemarin

                            if terjual > total_stok:
                                st.error(
                                    f"Jumlah terjual melebihi stok tersedia "
                                    f"({total_stok} porsi)."
                                )

                            else:
                                sisa_akhir = total_stok - terjual

                                supabase.table("daily_records").insert({
                                    "user_id": user_id,
                                    "menu_id": menu_id,
                                    "record_date": str(tanggal),
                                    "production_qty": produksi,
                                    "sold_qty": terjual,
                                    "leftover_qty": sisa_akhir,
                                    "selling_price": harga,
                                    "production_cost": biaya
                                }).execute()

                                st.success(
                                    "Data berhasil disimpan!"
                                )
                                st.rerun()

                        except Exception as e:
                            st.error(
                                "Data gagal disimpan. "
                                "Periksa apakah tanggal dan menu "
                                "tersebut sudah pernah dicatat."
                            )
                            st.caption(str(e))

        except Exception as e:
            st.error("Menu gagal dimuat.")
            st.caption(str(e))

    # ==========================================
    # AMBIL DATA RIWAYAT UNTUK ANALISIS
    # ==========================================

    elif menu_aktif == "Analisis":

        st.title("📊 Analisis Penjualan")
        st.write("Analisis perkembangan penjualan setiap menu.")

        try:
            semua_menu = (
                supabase.table("menus")
                .select("*")
                .eq("user_id", user_id)
                .execute()
            ).data or []

            semua_data = (
                supabase.table("daily_records")
                .select("*")
                .eq("user_id", user_id)
                .order("record_date")
                .execute()
            ).data or []

            if not semua_menu or not semua_data:
                st.info(
                    "Belum tersedia data untuk dianalisis. "
                    "Tambahkan menu dan input data penjualan terlebih dahulu."
                )

            else:

                nama_menu_dict = {
                    m["id"]: m["menu_name"] for m in semua_menu
                }

                pilihan_analisis = {
                    m["menu_name"]: m["id"] for m in semua_menu
                }

                nama_analisis = st.selectbox(
                    "Pilih Menu untuk Dianalisis",
                    list(pilihan_analisis.keys())
                )

                menu_id_analisis = pilihan_analisis[nama_analisis]

                data_menu = [
                    r for r in semua_data
                    if r["menu_id"] == menu_id_analisis
                ]

                if data_menu:

                    df = pd.DataFrame(data_menu)
                    df["record_date"] = pd.to_datetime(df["record_date"])

                    df = df.sort_values("record_date")

                    total_produksi = df["production_qty"].sum()
                    total_terjual = df["sold_qty"].sum()
                    total_sisa = df["leftover_qty"].sum()

                    rata_penjualan = df["sold_qty"].mean()

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Produksi",
                        f"{total_produksi:,} porsi"
                    )

                    col2.metric(
                        "Total Terjual",
                        f"{total_terjual:,} porsi"
                    )

                    col3.metric(
                        "Rata-rata Terjual",
                        f"{rata_penjualan:.1f} porsi"
                    )

                    st.markdown("---")
                    st.subheader("Grafik Penjualan")

                    grafik = df[
                        ["record_date", "sold_qty"]
                    ].copy()

                    grafik = grafik.rename(columns={
                        "record_date": "Tanggal",
                        "sold_qty": "Jumlah Terjual"
                    })

                    grafik = grafik.set_index("Tanggal")

                    st.line_chart(grafik)

                    st.subheader("Informasi Penjualan")

                    st.write(
                        f"Penjualan tertinggi: "
                        f"**{df['sold_qty'].max():,} porsi**"
                    )

                    st.write(
                        f"Penjualan terendah: "
                        f"**{df['sold_qty'].min():,} porsi**"
                    )

                    st.write(
                        f"Total sisa produk: **{total_sisa:,} porsi**"
                    )

                    st.write(
                        f"Jumlah catatan: **{len(df)} hari pencatatan**"
                    )

                    st.subheader("Tabel Data Penjualan")

                    tabel = df[[
                        "record_date",
                        "production_qty",
                        "sold_qty",
                        "leftover_qty"
                    ]].copy()

                    tabel.columns = [
                        "Tanggal",
                        "Produksi",
                        "Terjual",
                        "Sisa"
                    ]

                    st.dataframe(
                        tabel,
                        use_container_width=True,
                        hide_index=True
                    )

                else:
                    st.info("Belum ada catatan untuk menu ini.")

        except Exception as e:
            st.error("Analisis gagal dimuat.")
            st.caption(str(e))

    # ==========================================
    # HALAMAN REKOMENDASI PRODUKSI
    # ==========================================
 
    elif menu_aktif == "Rekomendasi Produksi":

        st.title("💡 Rekomendasi Produksi")
        st.write(
            "Rekomendasi dihitung menggunakan Simple Moving Average "
            "dari maksimal 7 catatan penjualan terakhir."
        )

        try:
            semua_menu = (
                supabase.table("menus")
                .select("*")
                .eq("user_id", user_id)
                .eq("is_active", True)
                .execute()
            ).data or []

            if not semua_menu:
                st.info("Tambahkan menu aktif terlebih dahulu.")

            else:

                pilihan_rekomendasi = {
                    m["menu_name"]: m["id"] for m in semua_menu
                }

                nama_rekomendasi = st.selectbox(
                    "Pilih Menu",
                    list(pilihan_rekomendasi.keys())
                )

                menu_id_rekomendasi = pilihan_rekomendasi[
                    nama_rekomendasi
                ]

                data_rekomendasi = (
                    supabase.table("daily_records")
                    .select("*")
                    .eq("user_id", user_id)
                    .eq("menu_id", menu_id_rekomendasi)
                    .order("record_date", desc=True)
                    .limit(7)
                    .execute()
                ).data or []

                if data_rekomendasi:

                    df_rekomendasi = pd.DataFrame(data_rekomendasi)

                    df_rekomendasi["sold_qty"] = pd.to_numeric(
                        df_rekomendasi["sold_qty"]
                    )

                    rata_ma = df_rekomendasi["sold_qty"].mean()

                    ramalan = math.ceil(rata_ma)

                    # Ambil sisa stok dari catatan terakhir
                    data_terakhir = (
                        supabase.table("daily_records")
                        .select("leftover_qty, record_date")
                        .eq("user_id", user_id)
                        .eq("menu_id", menu_id_rekomendasi)
                        .order("record_date", desc=True)
                        .limit(1)
                        .execute()
                    ).data or []

                    stok_sisa = (
                        int(data_terakhir[0]["leftover_qty"])
                        if data_terakhir else 0
                    )

                    rekomendasi = max(0, ramalan - stok_sisa)

                    st.markdown("---")
                    st.subheader("Hasil Rekomendasi")

                    st.metric(
                        "Ramalan Penjualan (MA)",
                        f"{ramalan:,} porsi"
                    )

                    st.metric(
                        "Stok Sisa Terakhir",
                        f"{stok_sisa:,} porsi"
                    )

                    st.metric(
                        "Rekomendasi Produksi Baru",
                        f"{rekomendasi:,} porsi"
                    )

                    st.info(
                        f"Untuk menu **{nama_rekomendasi}**, "
                        f"estimasi penjualan adalah **{ramalan} porsi**. "
                        f"Setelah dikurangi stok sisa {stok_sisa} porsi, "
                        f"produksi baru yang disarankan adalah "
                        f"**{rekomendasi} porsi**."
                    )

                    st.subheader("Data Penjualan untuk MA")

                    tabel_ma = df_rekomendasi[[
                        "record_date",
                        "sold_qty"
                    ]].copy()

                    tabel_ma["record_date"] = pd.to_datetime(
                        tabel_ma["record_date"]
                    ).dt.strftime("%d-%m-%Y")

                    tabel_ma = tabel_ma.sort_values(
                        "record_date",
                        ascending=False
                    )

                    tabel_ma.columns = [
                        "Tanggal",
                        "Jumlah Terjual"
                    ]

                    st.dataframe(
                        tabel_ma,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.caption(
                        "Metode yang digunakan adalah Simple Moving Average "
                        "(SMA), yaitu rata-rata penjualan maksimal 7 catatan "
                        "terakhir. Stok sisa dikurangkan dari ramalan untuk "
                        "menentukan jumlah produksi baru."
                    )

                else:
                    st.warning(
                        "Belum ada data penjualan untuk menu ini. "
                        "Input data terlebih dahulu agar rekomendasi "
                        "dapat dihitung."
                    )

        except Exception as e:
            st.error("Rekomendasi gagal dihitung.")
            st.caption(str(e))

    # ==========================================
    # HALAMAN RIWAYAT
    # ==========================================

    elif menu_aktif == "Riwayat":

        st.title("📚 Riwayat Produksi dan Penjualan")
        st.write("Lihat, ubah, dan hapus catatan harian usaha.")

        try:
            semua_menu = (
                supabase.table("menus")
                .select("*")
                .eq("user_id", user_id)
                .execute()
            ).data or []

            semua_data = (
                supabase.table("daily_records")
                .select("*")
                .eq("user_id", user_id)
                .order("record_date", desc=True)
                .execute()
            ).data or []

            nama_menu_dict = {
                m["id"]: m["menu_name"] for m in semua_menu
            }

            if semua_data:

                df_riwayat = pd.DataFrame(semua_data)

                df_riwayat["Nama Menu"] = df_riwayat[
                    "menu_id"
                ].map(nama_menu_dict)

                tabel_riwayat = df_riwayat[[
                    "record_date",
                    "Nama Menu",
                    "production_qty",
                    "sold_qty",
                    "leftover_qty",
                    "selling_price",
                    "production_cost"
                ]].copy()

                tabel_riwayat.columns = [
                    "Tanggal",
                    "Menu",
                    "Produksi",
                    "Terjual",
                    "Sisa",
                    "Harga Jual",
                    "Biaya Produksi"
                ]

                st.dataframe(
                    tabel_riwayat,
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown("---")
                st.subheader("Edit atau Hapus Data")

                pilihan_record = {
                    (
                        f"{r['record_date']} | "
                        f"{nama_menu_dict.get(r['menu_id'], 'Menu')}"
                    ): r
                    for r in semua_data
                }

                record_label = st.selectbox(
                    "Pilih Catatan",
                    list(pilihan_record.keys())
                )

                record = pilihan_record[record_label]

                with st.form("edit_record_form"):

                    tanggal_baru = st.date_input(
                        "Tanggal",
                        value=pd.to_datetime(
                            record["record_date"]
                        ).date()
                    )

                    produksi_baru = st.number_input(
                        "Jumlah Produksi",
                        min_value=0,
                        value=int(record["production_qty"]),
                        step=1
                    )

                    terjual_baru = st.number_input(
                        "Jumlah Terjual",
                        min_value=0,
                        value=int(record["sold_qty"]),
                        step=1
                    )

                    sisa_baru = st.number_input(
                        "Jumlah Sisa",
                        min_value=0,
                        value=int(record["leftover_qty"]),
                        step=1
                    )

                    harga_baru = st.number_input(
                        "Harga Jual (Rp)",
                        min_value=0,
                        value=int(float(record["selling_price"])),
                        step=1000
                    )

                    biaya_baru = st.number_input(
                        "Biaya Produksi (Rp)",
                        min_value=0,
                        value=int(float(record["production_cost"])),
                        step=1000
                    )

                    simpan_perubahan = st.form_submit_button(
                        "Simpan Perubahan",
                        use_container_width=True
                    )

                    if simpan_perubahan:

                        if terjual_baru > produksi_baru:
                            st.error(
                                "Jumlah terjual tidak boleh melebihi produksi."
                            )

                        elif sisa_baru > produksi_baru:
                            st.error(
                                "Jumlah sisa tidak boleh melebihi produksi."
                            )

                        elif terjual_baru + sisa_baru > produksi_baru:
                            st.error(
                                "Jumlah terjual dan sisa tidak boleh "
                                "melebihi produksi."
                            )

                        else:
                            try:
                                supabase.table("daily_records").update({
                                    "record_date": str(tanggal_baru),
                                    "production_qty": produksi_baru,
                                    "sold_qty": terjual_baru,
                                    "leftover_qty": sisa_baru,
                                    "selling_price": harga_baru,
                                    "production_cost": biaya_baru
                                }).eq("id", record["id"]).eq(
                                    "user_id", user_id
                                ).execute()

                                st.success("Data berhasil diperbarui.")
                                st.rerun()

                            except Exception as e:
                                st.error(
                                    "Perubahan gagal disimpan. "
                                    "Mungkin sudah ada catatan pada "
                                    "tanggal dan menu tersebut."
                                )
                                st.caption(str(e))

                if st.button(
                    "🗑️ Hapus Catatan Ini",
                    type="secondary",
                    use_container_width=True
                ):

                    try:
                        supabase.table("daily_records").delete().eq(
                            "id", record["id"]
                        ).eq("user_id", user_id).execute()

                        st.success("Catatan berhasil dihapus.")
                        st.rerun()

                    except Exception as e:
                        st.error("Catatan gagal dihapus.")
                        st.caption(str(e))

            else:
                st.info("Belum ada riwayat produksi dan penjualan.")

        except Exception as e:
            st.error("Riwayat gagal dimuat.")
            st.caption(str(e))


    # ==========================================
    # HALAMAN PROFIL USAHA
    # ==========================================

    elif menu_aktif == "Profil Usaha":

        st.title("🏪 Profil Usaha")
        st.write("Kelola informasi pemilik dan identitas usaha.")

        with st.form("profil_usaha_form"):

            nama_pemilik_baru = st.text_input(
                "Nama Pemilik Usaha",
                value=owner_name
            )

            nama_usaha_baru = st.text_input(
                "Nama Usaha",
                value=business_name
            )

            simpan_profil = st.form_submit_button(
                "Simpan Perubahan",
                use_container_width=True
            )

            if simpan_profil:

                if not nama_pemilik_baru.strip():
                    st.warning("Nama pemilik wajib diisi.")

                elif not nama_usaha_baru.strip():
                    st.warning("Nama usaha wajib diisi.")

                else:
                    try:
                        supabase.table("profiles").update({
                            "owner_name": nama_pemilik_baru.strip(),
                            "business_name": nama_usaha_baru.strip()
                        }).eq("id", user_id).execute()

                        st.success("Profil usaha berhasil diperbarui.")
                        st.rerun()

                    except Exception as e:
                        st.error("Profil gagal diperbarui.")
                        st.caption(str(e))

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")
st.markdown(
    "<center style='color:#718071;'>"
    "SI-PRO IKM · Sistem Pendukung Keputusan Produksi"
    "</center>",
    unsafe_allow_html=True
)
