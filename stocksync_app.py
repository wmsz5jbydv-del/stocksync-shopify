import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime
import requests

# ====================== PASSWORD PROTECTION ======================
if "password_correct" not in st.session_state:
    st.session_state.password_correct = False

def check_password():
    st.title("🔐 StockSync — Private Access")
    password = st.text_input("Enter app password", type="password", key="pw_input")
    if st.button("Unlock"):
        if password == st.secrets.get("app_password", "defaultpassword123"):
            st.session_state.password_correct = True
            st.rerun()
        else:
            st.error("❌ Wrong password")
    return False

if not st.session_state.password_correct:
    check_password()
    st.stop()

# ====================== DATABASE ======================
conn = sqlite3.connect("stock.db", check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                list_name TEXT,
                product_name TEXT,
                stock INTEGER,
                website_product_id TEXT,
                last_updated TEXT
             )''')
conn.commit()

def load_data(list_name):
    df = pd.read_sql_query("SELECT * FROM products WHERE list_name = ?", conn, params=(list_name,))
    if df.empty:
        default_data = pd.DataFrame({
            "product_name": ["Red Summer Dress", "Blue Evening Dress", "Black Casual Dress"],
            "stock": [10, 7, 12],
            "website_product_id": ["4123456789012345678", "4123456789012345679", "4123456789012345680"],
            "last_updated": [https://linkprotect.cudasvc.com/url?a=https%3a%2f%2fdatetime.now&c=E,1,GnGuv0BEKYsJuqqxahi-spwkBGZjoquuliurb02wuARJwz_8smt1fFY7cNQPILi8aQ9R_MioCeSOq4eYPHM7elKeYHtCtIGqnsgK5TbCIQ,,&typo=1().strftime("%Y-%m-%d %H:%M")] * 3
        })
        default_data["list_name"] = list_name
        default_data.to_sql("products", conn, if_exists="append", index=False)
    return df[["product_name", "stock", "website_product_id", "last_updated"]]

def save_data(df, list_name):
    c.execute("DELETE FROM products WHERE list_name = ?", (list_name,))
    conn.commit()
    df["list_name"] = list_name
    df.to_sql("products", conn, if_exists="append", index=False)

def sync_with_shopify(list_name, store_url, access_token):
    df = pd.read_sql_query("SELECT * FROM products WHERE list_name = ?", conn, params=(list_name,))
    if df.empty:
        st.warning("No products to sync")
        return
    https://linkprotect.cudasvc.com/url?a=https%3a%2f%2fst.info&c=E,1,Oh4Go16CfRcWanPZ7m6w4oe1xJBAhdDZAgnCZzBk-Kzg6kGmaiKwzkYGHUSHudjctzaldUO65t38HYml0gwppgXwtlVrCMAY0S0KmF_ZQlqWhnFaX1OAfCc8&typo=1(f"🔄 Pulling latest stock from Shopify for {len(df)} products...")
    updated_rows = []
    version = "2026-01"
    for _, row in df.iterrows():
        variant_id = str(row["website_product_id"]).strip()
        if not variant_id or not variant_id.isdigit():
            st.warning(f"⚠️ Skipping {row['product_name']} — invalid Variant ID")
            updated_rows.append(row)
            continue
        try:
            url = f"[https://{store_url}/admin/api/{version}/variants/{variant_id}.json]https://{store_url}/admin/api/{version}/variants/{variant_id}.json"
            headers = {"X-Shopify-Access-Token": access_token}
            resp = requests.get(url, headers=headers, timeout=10)
            if resp.status_code == 200:
                data = resp.json()["variant"]
                new_stock = data.get("inventory_quantity", row["stock"])
                row["stock"] = new_stock
                row["last_updated"] = https://linkprotect.cudasvc.com/url?a=https%3a%2f%2fdatetime.now&c=E,1,rwn2-fgBkrmrEhfc4OjleuJXwcOG9OWCXrQRTtlGdtwFPi1lfD5ooOtsgslFpdSO3yj_6bIDlZQyH0V8O-WFRKxszq8YiKafVqqoZ5aJK4wEi_3iPZTK6VZlHw,,&typo=1().strftime("%Y-%m-%d %H:%M")
                st.success(f"✅ {row['product_name']} → {new_stock}")
            else:
                st.error(f"❌ {row['product_name']}: {resp.status_code}")
        except Exception as e:
            st.error(f"❌ Error syncing {row['product_name']}: {e}")
        updated_rows.append(row)
    updated_df = pd.DataFrame(updated_rows)
    save_data(updated_df, list_name)
    st.success("🎉 Shopify sync complete!")

# ====================== MAIN APP ======================
st.set_page_config(page_title="StockSync — Shopify", page_icon="🛍️", layout="wide")
st.title("🛍️ StockSync for Shopify — Live Inventory (Private)")

st.sidebar.header("📋 Stocklists")
list_names = pd.read_sql_query("SELECT DISTINCT list_name FROM products", conn)["list_name"].tolist() or ["Dresses Collection"]
selected_list = st.sidebar.selectbox("Select list", list_names + ["➕ New list"])

if selected_list == "➕ New list":
    new_name = st.sidebar.text_input("New list name")
    if st.sidebar.button("Create list") and new_name:
        selected_list = new_name
        st.rerun()

st.sidebar.divider()
st.sidebar.header("🔑 Shopify Connection")
store_url = st.sidebar.text_input("Store URL", value="https://linkprotect.cudasvc.com/url?a=https%3a%2f%2fyourstore.myshopify.com&c=E,1,AZ4Tbn_gKGcI41hSSySH_f8npnHGM5bDAf83fbjuW5DqW1eZiFwJYTh1ySiMiEXo9z5scSTNpUTiQMxRY39s5s5b2TqvVarihtqhgWJG-mjL&typo=1")
access_token = st.sidebar.text_input("Admin API Access Token", type="password")

st.subheader(selected_list)
df = load_data(selected_list)

edited_df = st.data_editor(
    df,
    column_config={
        "stock": st.column_config.NumberColumn("Current Stock", min_value=0),
        "website_product_id": st.column_config.TextColumn("Shopify Variant ID"),
        "last_updated": st.column_config.TextColumn("Last Updated", disabled=True),
    },
    num_rows="dynamic",
    use_container_width=True
)

if st.button("💾 Save Changes", type="primary"):
    save_data(edited_df, selected_list)
    st.success("✅ Changes saved locally")

st.divider()
st.subheader("🔄 Sync with Shopify")
col1, col2 = st.columns(2)
with col1:
    if st.button("🚀 Pull Latest Stock from Shopify", type="primary"):
        if store_url and access_token:
            sync_with_shopify(selected_list, store_url, access_token)
            st.rerun()
        else:
            st.warning("Enter Shopify details in the sidebar")
with col2:
    if st.button("🧪 Simulate Online Sale (test)"):
        if not edited_df.empty:
            edited_df.loc[0, "stock"] = max(0, edited_df.loc[0, "stock"] - 1)
            edited_df.loc[0, "last_updated"] = https://linkprotect.cudasvc.com/url?a=https%3a%2f%2fdatetime.now&c=E,1,64NiVQrLgpQAIbYmSEkfMxmaAYoG8TxU90Cex7cuHniGueksgLiOalQXc-bGa_8010qKgu2XaFu0d8E4lPvoz53fF9p675pPRN9jft30AFfKwpyinrsqKGg,&typo=1().strftime("%Y-%m-%d %H:%M")
            save_data(edited_df, selected_list)
            st.success(f"📉 Simulated sale — {edited_df.loc[0, 'product_name']} stock reduced")
            st.rerun()