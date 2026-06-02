import os
from datetime import date

import pandas as pd
import streamlit as st
import oracledb


st.set_page_config(
    page_title="HotelNet - BDD Distribuită",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown(
    """
    <style>
        :root {
            --primary: #8B5CF6;
            --primary-dark: #5B21B6;
            --primary-soft: #F5F3FF;
            --primary-border: #E9D5FF;
            --sidebar-bg: #F5F3FF;
            --sidebar-bg-2: #EDE9FE;
            --page-bg: #FAF9FC;
            --card-bg: #FFFFFF;
            --text-main: #1F2937;
            --text-muted: #6B7280;
            --border-soft: #E5E7EB;
        }

        html, body, [class*="css"] {
            font-family: "Segoe UI", sans-serif;
        }

        .stApp {
            background: var(--page-bg);
            color: var(--text-main);
        }

        .block-container {
            padding-top: 2rem;
            padding-left: 3rem;
            padding-right: 3rem;
            max-width: 1300px;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, var(--sidebar-bg) 0%, var(--sidebar-bg-2) 100%);
            color: var(--text-main);
            border-right: 1px solid var(--primary-border);
        }

        section[data-testid="stSidebar"] * {
            color: var(--text-main) !important;
        }

        section[data-testid="stSidebar"] input {
            background-color: #FFFFFF !important;
            color: #111827 !important;
            border: 1px solid var(--primary-border) !important;
            border-radius: 9px !important;
        }

        section[data-testid="stSidebar"] label {
            font-weight: 600 !important;
            font-size: 13px !important;
            color: var(--text-main) !important;
        }

        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: var(--primary-dark) !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label {
            background: #FFFFFF;
            border: 1px solid var(--primary-border);
            border-radius: 10px;
            padding: 8px 10px;
            margin-bottom: 5px;
            color: var(--text-main) !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            background: var(--primary-soft);
            border-color: var(--primary);
        }

        h1, h2, h3, h4 {
            color: var(--primary-dark);
            font-weight: 750;
        }

        .main-title {
            padding: 24px 28px;
            border-radius: 18px;
            background: linear-gradient(135deg, #FFFFFF 0%, #F5F3FF 100%);
            border: 1px solid var(--primary-border);
            margin-bottom: 24px;
            box-shadow: 0 10px 24px rgba(76, 29, 149, 0.08);
        }

        .main-title h1 {
            color: var(--primary-dark);
            margin: 0;
            font-size: 32px;
            line-height: 1.2;
        }

        .main-title p {
            color: var(--text-muted);
            margin: 8px 0 0 0;
            font-size: 15px;
        }

        .section-card {
            background: var(--card-bg);
            border: 1px solid var(--primary-border);
            border-radius: 16px;
            padding: 18px 20px;
            margin: 14px 0 18px 0;
            box-shadow: 0 8px 20px rgba(76, 29, 149, 0.06);
        }

        .section-card h3 {
            margin-top: 0;
            color: var(--primary-dark);
            font-size: 24px;
        }

        .section-card p {
            color: var(--text-muted);
            margin-bottom: 0;
            font-size: 15px;
        }

        div[data-testid="stMetric"] {
            background: var(--card-bg);
            border: 1px solid var(--primary-border);
            border-radius: 16px;
            padding: 15px;
            box-shadow: 0 8px 18px rgba(76, 29, 149, 0.06);
        }

        div[data-testid="stMetric"] label {
            color: var(--primary-dark) !important;
            font-weight: 700;
            font-size: 13px;
        }

        div[data-testid="stMetric"] div {
            color: var(--primary) !important;
        }

        .stButton > button,
        .stFormSubmitButton > button {
            background: var(--primary) !important;
            color: white !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.58rem 1rem !important;
            font-weight: 700 !important;
            box-shadow: 0 6px 14px rgba(124, 58, 237, 0.20);
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            background: var(--primary-dark) !important;
            color: white !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            flex-wrap: wrap;
            border-bottom: 1px solid var(--border-soft);
        }

        .stTabs [data-baseweb="tab"] {
            background: white;
            border: 1px solid var(--primary-border);
            border-radius: 999px;
            padding: 8px 16px;
            color: var(--primary-dark);
            font-weight: 700;
        }

        .stTabs [aria-selected="true"] {
            background: var(--primary-soft) !important;
            color: var(--primary-dark) !important;
            border: 1px solid var(--primary) !important;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid var(--border-soft);
            border-radius: 14px;
            overflow: hidden;
            box-shadow: 0 6px 16px rgba(31, 41, 55, 0.05);
            background: white;
        }

        .stAlert {
            border-radius: 12px;
        }

        input, textarea, select {
            border-radius: 9px !important;
        }

        @media (max-width: 900px) {
            .block-container {
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }

            .main-title {
                padding: 18px;
            }

            .main-title h1 {
                font-size: 25px;
            }

            .main-title p {
                font-size: 14px;
            }

            .section-card {
                padding: 15px;
            }

            div[data-testid="column"] {
                width: 100% !important;
                flex: 1 1 100% !important;
                min-width: 100% !important;
            }
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="main-title">
        <h1>HotelNet - Bază de date distribuită</h1>
        <p>Interfață Streamlit pentru acces local, acces global și demonstrarea operațiilor LMD.</p>
    </div>
    """,
    unsafe_allow_html=True
)

def env(name: str, default: str) -> str:
    return os.getenv(name, default)


@st.cache_resource(show_spinner=False)
def get_connection(user: str, password: str, host: str, port: str, service: str):
    dsn = f"{host}:{port}/{service}"
    return oracledb.connect(user=user, password=password, dsn=dsn)


def run_query(conn, sql: str, params: dict | None = None) -> pd.DataFrame:
    return pd.read_sql(sql, conn, params=params or {})


def run_dml(conn, sql: str, params: dict | None = None) -> None:
    with conn.cursor() as cur:
        cur.execute(sql, params or {})
    conn.commit()


def run_transaction(conn, statements: list[tuple[str, dict]]) -> None:
    try:
        with conn.cursor() as cur:
            for sql, params in statements:
                cur.execute(sql, params)
        conn.commit()
    except Exception:
        conn.rollback()
        raise


def safe_query(conn, sql: str, params: dict | None = None):
    try:
        return run_query(conn, sql, params)
    except Exception as exc:
        st.error("Eroare la interogare.")
        st.exception(exc)
        return None


def safe_dml(conn, sql: str, params: dict | None = None) -> bool:
    try:
        run_dml(conn, sql, params)
        return True
    except Exception as exc:
        st.error("Eroare la operația LMD.")
        st.exception(exc)
        return False


def section(title: str, text: str):
    st.markdown(
        f"""
        <div class="section-card">
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def table_has_column(conn, table_name: str, column_name: str) -> bool:
    df = safe_query(
        conn,
        """
        SELECT COUNT(*) AS nr
        FROM user_tab_columns
        WHERE table_name = UPPER(:table_name)
          AND column_name = UPPER(:column_name)
        """,
        {"table_name": table_name, "column_name": column_name}
    )

    if df is None or df.empty:
        return False

    return int(df.iloc[0]["NR"]) > 0


with st.sidebar:
    st.header("Conexiuni Oracle")

    st.markdown("### BDD_GLOBAL")
    global_user = st.text_input("User global", value=env("ORACLE_GLOBAL_USER", "bdd_global"))
    global_password = st.text_input(
        "Parolă global",
        value=env("ORACLE_GLOBAL_PASSWORD", "bdd_global"),
        type="password"
    )
    global_host = st.text_input("Host global", value=env("ORACLE_GLOBAL_HOST", "localhost"))
    global_port = st.text_input("Port global", value=env("ORACLE_GLOBAL_PORT", "1522"))
    global_service = st.text_input("Service global", value=env("ORACLE_GLOBAL_SERVICE", "FREEPDB1"))

    st.divider()

    st.markdown("### Noduri locale")
    am_user = st.text_input("User BD_AM", value=env("ORACLE_AM_USER", "bdd_am"))
    am_password = st.text_input(
        "Parolă BD_AM",
        value=env("ORACLE_AM_PASSWORD", "bdd_am"),
        type="password"
    )
    am_port = st.text_input("Port BD_AM", value=env("ORACLE_AM_PORT", "1522"))

    eu_user = st.text_input("User BD_EU", value=env("ORACLE_EU_USER", "bdd_eu"))
    eu_password = st.text_input(
        "Parolă BD_EU",
        value=env("ORACLE_EU_PASSWORD", "bdd_eu"),
        type="password"
    )
    eu_port = st.text_input("Port BD_EU", value=env("ORACLE_EU_PORT", "1523"))

    st.divider()

    page = st.radio(
        "Meniu",
        [
            "Dashboard global",
            "Gestiune locală BD_AM / BD_EU",
            "Vizualizare globală",
            "Update global",
            "Demonstrație LMD local -> global",
            "Venituri pe hotel",
            "Clienți"
        ]
    )


def get_global_conn():
    return get_connection(
        global_user,
        global_password,
        global_host,
        global_port,
        global_service
    )


def get_am_conn():
    return get_connection(
        am_user,
        am_password,
        "localhost",
        am_port,
        "FREEPDB1"
    )


def get_eu_conn():
    return get_connection(
        eu_user,
        eu_password,
        "localhost",
        eu_port,
        "FREEPDB1"
    )



COUNTS_SQL = """
SELECT 'V_ORAS' AS obiect, COUNT(*) AS nr FROM v_oras
UNION ALL SELECT 'V_HOTEL', COUNT(*) FROM v_hotel
UNION ALL SELECT 'V_CAMERA', COUNT(*) FROM v_camera
UNION ALL SELECT 'V_REZERVARE', COUNT(*) FROM v_rezervare
UNION ALL SELECT 'V_CLIENT', COUNT(*) FROM v_client
UNION ALL SELECT 'SERVICIU', COUNT(*) FROM serviciu
UNION ALL SELECT 'TIP_CAMERA', COUNT(*) FROM tip_camera
"""

GLOBAL_HOTELS_SQL = """
SELECT
    h.id_hotel,
    h.nume AS hotel,
    h.adresa,
    h.rating,
    o.nume AS oras,
    o.regiune
FROM v_hotel h
JOIN v_oras o ON h.id_oras = o.id_oras
ORDER BY o.regiune, h.id_hotel
"""

GLOBAL_CLIENTS_SQL = """
SELECT
    id_client,
    nume,
    prenume,
    email,
    telefon
FROM v_client
ORDER BY id_client
"""

GLOBAL_SERVICES_SQL = """
SELECT
    id_serviciu,
    nume,
    pret
FROM serviciu
ORDER BY id_serviciu
"""

GLOBAL_RESERVATIONS_SQL = """
SELECT
    r.id_rezervare,
    r.checkin,
    r.checkout,
    r.status,
    r.pret_total,
    r.id_client,
    r.id_camera
FROM v_rezervare r
ORDER BY r.id_rezervare
"""

REVENUE_SQL = """
SELECT 
    o.regiune,
    h.nume AS hotel,
    COUNT(r.id_rezervare) AS nr_rezervari,
    SUM(p.suma) AS venit_total
FROM v_rezervare r
JOIN v_camera c ON r.id_camera = c.id_camera
JOIN v_hotel h ON c.id_hotel = h.id_hotel
JOIN v_oras o ON h.id_oras = o.id_oras
JOIN v_plata p ON r.id_rezervare = p.id_rezervare
WHERE r.status IN ('CONFIRMATA', 'FINALIZATA')
GROUP BY o.regiune, h.nume
ORDER BY o.regiune, venit_total DESC
"""
if page == "Dashboard global":
    section(
        "Dashboard global",
        "Această pagină se conectează la BDD_GLOBAL și afișează date reconstruite prin view-uri și sinonime."
    )

    df = safe_query(get_global_conn(), COUNTS_SQL)

    if df is not None:
        cols = st.columns(4)

        for i, row in df.iterrows():
            cols[i % 4].metric(str(row["OBIECT"]), int(row["NR"]))

        st.dataframe(df, use_container_width=True)

elif page == "Gestiune locală BD_AM / BD_EU":
    section(
        "Gestiune baze locale",
        "Această pagină lucrează direct cu fragmentele fizice locale și include fluxul de creare rezervare."
    )

    nod = st.selectbox(
        "Alege nodul local",
        ["BD_AM - regiunea SUD", "BD_EU - regiunea NORD"]
    )

    if nod.startswith("BD_AM"):
        conn = get_am_conn()
        suffix = "am"
    else:
        conn = get_eu_conn()
        suffix = "eu"

    st.info(
        f"Nod selectat: {nod}. "
        f"Tabele utilizate: HOTEL_{suffix.upper()}, REZERVARE_{suffix.upper()}, PLATA_{suffix.upper()}."
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Hoteluri locale",
            "Rezervări locale",
            "Plăți locale",
            "Creare rezervare",
            "Gestiune plăți"
        ]
    )
    with tab1:
        df = safe_query(
            conn,
            f"""
            SELECT
                h.id_hotel,
                h.nume,
                h.adresa,
                h.rating,
                o.nume AS oras,
                o.regiune
            FROM hotel_{suffix} h
            JOIN oras_{suffix} o ON h.id_oras = o.id_oras
            ORDER BY h.id_hotel
            """
        )

        if df is not None:
            st.dataframe(df, use_container_width=True)
    with tab2:
        df = safe_query(
            conn,
            f"""
            SELECT
                id_rezervare,
                checkin,
                checkout,
                status,
                pret_total,
                id_client,
                id_camera
            FROM rezervare_{suffix}
            ORDER BY id_rezervare
            """
        )

        if df is not None:
            st.dataframe(df, use_container_width=True)
    with tab3:
        plata_table = f"plata_{suffix}"
        has_status = table_has_column(conn, plata_table, "status")

        if has_status:
            sql_plata = f"""
            SELECT
                id_plata,
                suma,
                data,
                metoda,
                status,
                id_rezervare
            FROM {plata_table}
            ORDER BY id_plata
            """
        else:
            sql_plata = f"""
            SELECT
                id_plata,
                suma,
                data,
                metoda,
                id_rezervare
            FROM {plata_table}
            ORDER BY id_plata
            """

        df = safe_query(conn, sql_plata)

        if df is not None:
            st.dataframe(df, use_container_width=True)
    with tab4:
        st.markdown("#### Creare rezervare hotel")
        st.caption(
            "Flux local de tip INSERT: se creează o rezervare și plata asociată pe nodul selectat."
        )

        if suffix == "am":
            clienti_sql = """
            SELECT id_client, nume, prenume
            FROM client_identitate_am
            ORDER BY id_client
            """
        else:
            clienti_sql = """
            SELECT id_client, nume, prenume
            FROM client_identitate_am@link_bd_am
            ORDER BY id_client
            """

        clienti_df = safe_query(conn, clienti_sql)

        camere_df = safe_query(
            conn,
            f"""
            SELECT
                id_camera,
                id_hotel,
                status,
                pret_noapte
            FROM camera_{suffix}
            ORDER BY id_camera
            """
        )

        if clienti_df is not None and camere_df is not None:
            st.markdown("##### Camere disponibile pe nodul selectat")
            st.dataframe(camere_df, use_container_width=True)

            if clienti_df.empty or camere_df.empty:
                st.warning("Nu există clienți sau camere disponibile pentru creare rezervare.")
            else:
                clienti_df["CLIENT_LABEL"] = (
                    clienti_df["ID_CLIENT"].astype(str)
                    + " - "
                    + clienti_df["NUME"].astype(str)
                    + " "
                    + clienti_df["PRENUME"].astype(str)
                )

                camere_df["CAMERA_LABEL"] = (
                    camere_df["ID_CAMERA"].astype(str)
                    + " | Hotel "
                    + camere_df["ID_HOTEL"].astype(str)
                    + " | "
                    + camere_df["STATUS"].astype(str)
                    + " | "
                    + camere_df["PRET_NOAPTE"].astype(str)
                    + " lei/noapte"
                )

                with st.form("create_rezervare_form"):
                    client_label = st.selectbox(
                        "Client",
                        clienti_df["CLIENT_LABEL"].tolist()
                    )

                    camera_label = st.selectbox(
                        "Camera",
                        camere_df["CAMERA_LABEL"].tolist()
                    )

                    checkin = st.date_input("Check-in", value=date.today())
                    checkout = st.date_input("Check-out", value=date.today())

                    pret_total = st.number_input(
                        "Preț total",
                        min_value=1.0,
                        step=50.0,
                        value=500.0
                    )

                    metoda = st.selectbox(
                        "Metodă plată",
                        ["CARD", "CASH", "TRANSFER"]
                    )

                    submitted = st.form_submit_button("Creează rezervare și plată")

                if submitted:
                    id_client = int(client_label.split(" - ")[0])
                    id_camera = int(camera_label.split(" | ")[0])

                    if checkout <= checkin:
                        st.error("Data de check-out trebuie să fie după data de check-in.")
                    else:
                        try:
                            id_rez_df = run_query(
                                conn,
                                f"""
                                SELECT NVL(MAX(id_rezervare), 0) + 1 AS id_rezervare
                                FROM rezervare_{suffix}
                                """
                            )

                            id_plata_df = run_query(
                                conn,
                                f"""
                                SELECT NVL(MAX(id_plata), 0) + 1 AS id_plata
                                FROM plata_{suffix}
                                """
                            )

                            new_id_rezervare = int(id_rez_df.iloc[0]["ID_REZERVARE"])
                            new_id_plata = int(id_plata_df.iloc[0]["ID_PLATA"])

                            plata_table = f"plata_{suffix}"
                            has_status = table_has_column(conn, plata_table, "status")

                            insert_rezervare_sql = f"""
                            INSERT INTO rezervare_{suffix}
                            (id_rezervare, checkin, checkout, status, pret_total, id_client, id_camera)
                            VALUES
                            (:id_rezervare, :checkin, :checkout, 'CONFIRMATA', :pret_total, :id_client, :id_camera)
                            """

                            if has_status:
                                insert_plata_sql = f"""
                                INSERT INTO plata_{suffix}
                                (id_plata, suma, data, metoda, status, id_rezervare)
                                VALUES
                                (:id_plata, :suma, SYSDATE, :metoda, 'ACCEPTATA', :id_rezervare)
                                """
                            else:
                                insert_plata_sql = f"""
                                INSERT INTO plata_{suffix}
                                (id_plata, suma, data, metoda, id_rezervare)
                                VALUES
                                (:id_plata, :suma, SYSDATE, :metoda, :id_rezervare)
                                """

                            statements = [
                                (
                                    insert_rezervare_sql,
                                    {
                                        "id_rezervare": new_id_rezervare,
                                        "checkin": checkin,
                                        "checkout": checkout,
                                        "pret_total": float(pret_total),
                                        "id_client": id_client,
                                        "id_camera": id_camera
                                    }
                                ),
                                (
                                    insert_plata_sql,
                                    {
                                        "id_plata": new_id_plata,
                                        "suma": float(pret_total),
                                        "metoda": metoda,
                                        "id_rezervare": new_id_rezervare
                                    }
                                )
                            ]

                            run_transaction(conn, statements)

                            st.success(
                                f"Rezervarea {new_id_rezervare} și plata {new_id_plata} au fost create pe {nod}."
                            )

                            if has_status:
                                verificare_sql = f"""
                                SELECT
                                    r.id_rezervare,
                                    r.checkin,
                                    r.checkout,
                                    r.status AS status_rezervare,
                                    r.pret_total,
                                    r.id_client,
                                    r.id_camera,
                                    p.id_plata,
                                    p.suma,
                                    p.metoda,
                                    p.status AS status_plata
                                FROM rezervare_{suffix} r
                                JOIN plata_{suffix} p
                                  ON r.id_rezervare = p.id_rezervare
                                WHERE r.id_rezervare = :id_rezervare
                                """
                            else:
                                verificare_sql = f"""
                                SELECT
                                    r.id_rezervare,
                                    r.checkin,
                                    r.checkout,
                                    r.status AS status_rezervare,
                                    r.pret_total,
                                    r.id_client,
                                    r.id_camera,
                                    p.id_plata,
                                    p.suma,
                                    p.metoda
                                FROM rezervare_{suffix} r
                                JOIN plata_{suffix} p
                                  ON r.id_rezervare = p.id_rezervare
                                WHERE r.id_rezervare = :id_rezervare
                                """

                            verificare = safe_query(
                                conn,
                                verificare_sql,
                                {"id_rezervare": new_id_rezervare}
                            )

                            if verificare is not None:
                                st.markdown("##### Verificare rezervare creată")
                                st.dataframe(verificare, use_container_width=True)

                        except Exception as exc:
                            st.error("Crearea rezervării a eșuat.")
                            st.exception(exc)
    with tab5:
        st.markdown("#### Gestiune plăți")
        st.caption(
            "Acest tab permite actualizarea unei plăți pe nodul local selectat."
        )

        plata_table = f"plata_{suffix}"
        has_status = table_has_column(conn, plata_table, "status")

        if has_status:
            plati_df = safe_query(
                conn,
                f"""
                SELECT id_plata, suma, data, metoda, status, id_rezervare
                FROM plata_{suffix}
                ORDER BY id_plata DESC
                FETCH FIRST 20 ROWS ONLY
                """
            )
        else:
            plati_df = safe_query(
                conn,
                f"""
                SELECT id_plata, suma, data, metoda, id_rezervare
                FROM plata_{suffix}
                ORDER BY id_plata DESC
                FETCH FIRST 20 ROWS ONLY
                """
            )

        if plati_df is not None:
            st.dataframe(plati_df, use_container_width=True)

            if plati_df.empty:
                st.warning("Nu există plăți disponibile pentru actualizare.")
            else:
                if has_status:
                    with st.form("update_plata_status_form"):
                        id_plata = st.selectbox(
                            "Alege plata",
                            plati_df["ID_PLATA"].tolist()
                        )

                        status_nou = st.selectbox(
                            "Status nou",
                            ["IN_PROCESARE", "ACCEPTATA", "RESPINSA", "RAMBURSATA"]
                        )

                        submitted = st.form_submit_button("Actualizează status plată")

                    if submitted:
                        ok = safe_dml(
                            conn,
                            f"""
                            UPDATE plata_{suffix}
                            SET status = :status
                            WHERE id_plata = :id_plata
                            """,
                            {
                                "status": status_nou,
                                "id_plata": int(id_plata)
                            }
                        )

                        if ok:
                            st.success(f"Statusul plății {id_plata} a fost actualizat.")

                            verificare = safe_query(
                                conn,
                                f"""
                                SELECT id_plata, suma, metoda, status, id_rezervare
                                FROM plata_{suffix}
                                WHERE id_plata = :id_plata
                                """,
                                {"id_plata": int(id_plata)}
                            )

                            if verificare is not None:
                                st.dataframe(verificare, use_container_width=True)

                else:
                    st.warning(
                        "Tabela PLATA nu are coloana STATUS. Aplicația va actualiza METODA de plată."
                    )

                    with st.form("update_plata_metoda_form"):
                        id_plata = st.selectbox(
                            "Alege plata",
                            plati_df["ID_PLATA"].tolist()
                        )

                        metoda_noua = st.selectbox(
                            "Metodă nouă",
                            ["CARD", "CASH", "TRANSFER"]
                        )

                        submitted = st.form_submit_button("Actualizează metoda de plată")

                    if submitted:
                        ok = safe_dml(
                            conn,
                            f"""
                            UPDATE plata_{suffix}
                            SET metoda = :metoda
                            WHERE id_plata = :id_plata
                            """,
                            {
                                "metoda": metoda_noua,
                                "id_plata": int(id_plata)
                            }
                        )

                        if ok:
                            st.success(f"Metoda plății {id_plata} a fost actualizată.")

                            verificare = safe_query(
                                conn,
                                f"""
                                SELECT id_plata, suma, metoda, id_rezervare
                                FROM plata_{suffix}
                                WHERE id_plata = :id_plata
                                """,
                                {"id_plata": int(id_plata)}
                            )

                            if verificare is not None:
                                st.dataframe(verificare, use_container_width=True)
elif page == "Vizualizare globală":
    section(
        "Vizualizare bază globală",
        "Această pagină folosește doar obiectele definite în BDD_GLOBAL."
    )

    tab1, tab2, tab3 = st.tabs(
        ["Fragmente orizontale", "Fragmente verticale", "Relații replicate"]
    )

    with tab1:
        st.markdown("#### V_HOTEL și V_REZERVARE")
        st.caption("View-urile reunesc fragmentele AM și EU prin UNION ALL.")

        df_h = safe_query(get_global_conn(), GLOBAL_HOTELS_SQL)

        if df_h is not None:
            st.dataframe(df_h, use_container_width=True)

        df_r = safe_query(get_global_conn(), GLOBAL_RESERVATIONS_SQL)

        if df_r is not None:
            st.dataframe(df_r, use_container_width=True)

    with tab2:
        st.markdown("#### V_CLIENT")
        st.caption("V_CLIENT reconstruiește relația CLIENT din fragmente verticale.")

        df = safe_query(get_global_conn(), GLOBAL_CLIENTS_SQL)

        if df is not None:
            st.dataframe(df, use_container_width=True)

    with tab3:
        st.markdown("#### SERVICIU și TIP_CAMERA")
        st.caption("Tabelele replicate sunt accesate transparent prin sinonime.")

        df_s = safe_query(get_global_conn(), GLOBAL_SERVICES_SQL)

        if df_s is not None:
            st.dataframe(df_s, use_container_width=True)

        df_tc = safe_query(
            get_global_conn(),
            """
            SELECT
                id_tip_camera,
                nume,
                capacitate
            FROM tip_camera
            ORDER BY id_tip_camera
            """
        )

        if df_tc is not None:
            st.dataframe(df_tc, use_container_width=True)


elif page == "Update global":
    section(
        "Update global prin BDD_GLOBAL",
        "Operațiile UPDATE sunt executate pe view-uri globale, iar rezultatul este verificat direct pe nodurile locale."
    )

    tab1, tab2 = st.tabs(["Update V_HOTEL", "Update V_CLIENT"])

    with tab1:
        st.markdown("#### Actualizare rating hotel prin V_HOTEL")
        st.caption("Necesită trigger-ul TRG_UPD_HOTEL_GLOBAL pe V_HOTEL.")

        df = safe_query(get_global_conn(), GLOBAL_HOTELS_SQL)

        if df is not None:
            st.dataframe(df, use_container_width=True)

        with st.form("upd_hotel"):
            id_hotel = st.number_input(
                "ID hotel",
                min_value=1,
                step=1,
                value=1
            )

            rating = st.number_input(
                "Rating nou",
                min_value=1.0,
                max_value=5.0,
                step=0.1,
                value=4.6
            )

            submitted = st.form_submit_button("Actualizează rating")

        if submitted:
            ok = safe_dml(
                get_global_conn(),
                """
                UPDATE v_hotel
                SET rating = :rating
                WHERE id_hotel = :id_hotel
                """,
                {
                    "rating": float(rating),
                    "id_hotel": int(id_hotel)
                }
            )

            if ok:
                st.success("Rating actualizat prin V_HOTEL.")

                df_check = safe_query(
                    get_global_conn(),
                    """
                    SELECT
                        h.id_hotel,
                        h.nume,
                        h.rating,
                        o.regiune
                    FROM v_hotel h
                    JOIN v_oras o ON h.id_oras = o.id_oras
                    WHERE h.id_hotel = :id_hotel
                    """,
                    {"id_hotel": int(id_hotel)}
                )

                if df_check is not None:
                    st.markdown("##### Verificare globală în V_HOTEL")
                    st.dataframe(df_check, use_container_width=True)

                st.markdown("##### Verificare directă pe nodurile locale")

                col_am, col_eu = st.columns(2)

                with col_am:
                    st.markdown("###### BD_AM - HOTEL_AM")
                    df_am = safe_query(
                        get_am_conn(),
                        """
                        SELECT id_hotel, nume, rating
                        FROM hotel_am
                        WHERE id_hotel = :id_hotel
                        """,
                        {"id_hotel": int(id_hotel)}
                    )

                    if df_am is not None:
                        st.dataframe(df_am, use_container_width=True)

                with col_eu:
                    st.markdown("###### BD_EU - HOTEL_EU")
                    df_eu = safe_query(
                        get_eu_conn(),
                        """
                        SELECT id_hotel, nume, rating
                        FROM hotel_eu
                        WHERE id_hotel = :id_hotel
                        """,
                        {"id_hotel": int(id_hotel)}
                    )

                    if df_eu is not None:
                        st.dataframe(df_eu, use_container_width=True)

    with tab2:
        st.markdown("#### Actualizare telefon client prin V_CLIENT")
        st.caption("Necesită trigger-ul TRG_UPD_CLIENT_GLOBAL pe V_CLIENT.")

        df = safe_query(get_global_conn(), GLOBAL_CLIENTS_SQL)

        if df is not None:
            st.dataframe(df, use_container_width=True)

        with st.form("upd_client"):
            id_client = st.number_input(
                "ID client",
                min_value=1,
                step=1,
                value=1
            )

            telefon = st.text_input(
                "Telefon nou",
                value="0712345678"
            )

            submitted = st.form_submit_button("Actualizează telefon")

        if submitted:
            ok = safe_dml(
                get_global_conn(),
                """
                UPDATE v_client
                SET telefon = :telefon
                WHERE id_client = :id_client
                """,
                {
                    "telefon": telefon,
                    "id_client": int(id_client)
                }
            )

            if ok:
                st.success("Telefon actualizat prin V_CLIENT.")

                df_check = safe_query(
                    get_global_conn(),
                    """
                    SELECT *
                    FROM v_client
                    WHERE id_client = :id_client
                    """,
                    {"id_client": int(id_client)}
                )

                if df_check is not None:
                    st.markdown("##### Verificare globală în V_CLIENT")
                    st.dataframe(df_check, use_container_width=True)

                st.markdown("##### Verificare directă pe fragmentele fizice")

                col_am, col_eu = st.columns(2)

                with col_am:
                    st.markdown("###### BD_AM - CLIENT_IDENTITATE_AM")
                    df_am = safe_query(
                        get_am_conn(),
                        """
                        SELECT id_client, nume, prenume
                        FROM client_identitate_am
                        WHERE id_client = :id_client
                        """,
                        {"id_client": int(id_client)}
                    )

                    if df_am is not None:
                        st.dataframe(df_am, use_container_width=True)

                with col_eu:
                    st.markdown("###### BD_EU - CLIENT_CONTACT_EU")
                    df_eu = safe_query(
                        get_eu_conn(),
                        """
                        SELECT id_client, email, telefon
                        FROM client_contact_eu
                        WHERE id_client = :id_client
                        """,
                        {"id_client": int(id_client)}
                    )

                    if df_eu is not None:
                        st.dataframe(df_eu, use_container_width=True)


elif page == "Demonstrație LMD local -> global":
    section(
        "Demonstrație LMD local -> global",
        "Modificările făcute pe fragmente locale devin vizibile în view-urile globale sau în copiile replicate."
    )

    tab1, tab2 = st.tabs(["Fragment orizontal", "Relație replicată"])

    with tab1:
        st.markdown("#### UPDATE local pe REZERVARE_AM, verificare în V_REZERVARE")
        st.caption(
            "Operația locală se execută pe BD_AM, iar verificarea se face în BDD_GLOBAL."
        )

        df = safe_query(
            get_am_conn(),
            """
            SELECT
                id_rezervare,
                status,
                pret_total
            FROM rezervare_am
            ORDER BY id_rezervare
            """
        )

        if df is not None:
            st.dataframe(df, use_container_width=True)

        with st.form("local_rez"):
            id_rez = st.number_input(
                "ID rezervare AM",
                min_value=1,
                step=1,
                value=1
            )

            status = st.selectbox(
                "Status nou",
                ["NECONFIRMATA", "CONFIRMATA", "ANULATA", "FINALIZATA"],
                index=3
            )

            submitted = st.form_submit_button(
                "Actualizează local și verifică global"
            )

        if submitted:
            ok = safe_dml(
                get_am_conn(),
                """
                UPDATE rezervare_am
                SET status = :status
                WHERE id_rezervare = :id_rez
                """,
                {
                    "status": status,
                    "id_rez": int(id_rez)
                }
            )

            if ok:
                st.success("Rezervare actualizată local în REZERVARE_AM.")

                df_global = safe_query(
                    get_global_conn(),
                    """
                    SELECT
                        id_rezervare,
                        status,
                        pret_total
                    FROM v_rezervare
                    WHERE id_rezervare = :id_rez
                    """,
                    {"id_rez": int(id_rez)}
                )

                if df_global is not None:
                    st.markdown("##### Verificare în V_REZERVARE")
                    st.dataframe(df_global, use_container_width=True)

    with tab2:
        st.markdown(
            "#### UPDATE local pe SERVICIU_AM, verificare în SERVICIU_EU și sinonim global SERVICIU"
        )

        st.caption(
            "Trigger-ul de sincronizare propagă modificarea din SERVICIU_AM în SERVICIU_EU."
        )

        df = safe_query(
            get_am_conn(),
            """
            SELECT
                id_serviciu,
                nume,
                pret
            FROM serviciu_am
            ORDER BY id_serviciu
            """
        )

        if df is not None:
            st.dataframe(df, use_container_width=True)

        with st.form("local_serv"):
            id_serv = st.number_input(
                "ID serviciu",
                min_value=1,
                step=1,
                value=1
            )

            pret = st.number_input(
                "Preț nou",
                min_value=1.0,
                step=1.0,
                value=99.0
            )

            submitted = st.form_submit_button(
                "Actualizează SERVICIU_AM și verifică replicarea"
            )

        if submitted:
            ok = safe_dml(
                get_am_conn(),
                """
                UPDATE serviciu_am
                SET pret = :pret
                WHERE id_serviciu = :id_serv
                """,
                {
                    "pret": float(pret),
                    "id_serv": int(id_serv)
                }
            )

            if ok:
                st.success("Serviciu actualizat local în SERVICIU_AM.")

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("##### Verificare directă în SERVICIU_EU")

                    df_eu = safe_query(
                        get_am_conn(),
                        """
                        SELECT
                            id_serviciu,
                            nume,
                            pret
                        FROM serviciu_eu@link_bd_eu
                        WHERE id_serviciu = :id_serv
                        """,
                        {"id_serv": int(id_serv)}
                    )

                    if df_eu is not None:
                        st.dataframe(df_eu, use_container_width=True)

                with col2:
                    st.markdown("##### Verificare prin sinonimul global SERVICIU")

                    df_glob = safe_query(
                        get_global_conn(),
                        """
                        SELECT
                            id_serviciu,
                            nume,
                            pret
                        FROM serviciu
                        WHERE id_serviciu = :id_serv
                        """,
                        {"id_serv": int(id_serv)}
                    )

                    if df_glob is not None:
                        st.dataframe(df_glob, use_container_width=True)


elif page == "Venituri pe hotel":
    section(
        "Venituri pe hotel și regiune",
        "Cerere SQL complexă folosită și în partea de optimizare."
    )

    df = safe_query(get_global_conn(), REVENUE_SQL)

    if df is not None:
        st.dataframe(df, use_container_width=True)

        if not df.empty:
            st.bar_chart(df[["HOTEL", "VENIT_TOTAL"]].set_index("HOTEL"))

elif page == "Clienți":
    section(
        "Clienți reconstruiți global",
        "Această pagină afișează relația CLIENT reconstruită prin V_CLIENT."
    )

    df = safe_query(get_global_conn(), GLOBAL_CLIENTS_SQL)

    if df is not None:
        st.dataframe(df, use_container_width=True)