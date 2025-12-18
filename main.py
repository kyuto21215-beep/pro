import streamlit as st
import time

# ページの設定
st.set_page_config(page_title="バレー特訓ログ", layout="centered")

st.title("🏐 バレーボール特訓ログ")

# サイドバーでレベル切り替え
level = st.sidebar.radio("レベル選択", ["ホーム", "初級", "中級", "上級"])

if level == "ホーム":
    st.write("今日のトレーニングを開始しましょう！レベルを選んでください。")
    st.info("スマホのホーム画面に追加すると、いつでもすぐに起動できます。")

else:
    st.header(f"🔥 {level}メニュー")
    
    # --- 1. トレーニング・チェックリスト機能 ---
    st.subheader("今日のメニュー（達成したらチェック！）")
    
    # レベルごとの種目
    menu_items = {
        "初級": ["スクワット", "膝つき腕立て", "プランク"],
        "中級": ["ジャンピングスクワット", "腕立て伏せ", "レッグレイズ"],
        "上級": ["ボックスジャンプ", "クラップ腕立て", "V字腹筋"]
    }
    
    for item in menu_items[level]:
        st.checkbox(item, key=item) # チェックボックスを表示

    st.divider()

    # --- 2. タイマー機能（ストレッチ用） ---
    st.subheader("🧘 ストレッチタイマー")
    st.write("各30秒しっかり伸ばしましょう。")
    
    if st.button("タイマースタート (30秒)"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        for i in range(30):
            # 1秒ずつカウントダウン
            time.sleep(1)
            progress_bar.progress((i + 1) / 30)
            status_text.text(f"あと {29 - i} 秒...")
        st.success("お疲れ様！次の種目へ！")
        st.balloons() # 終わったら紙吹雪でお祝い

    st.divider()
    
    # --- 3. 記録保存ボタン（簡易版） ---
    if st.button("今日のトレーニングを完了！"):
        st.toast("記録しました！明日も頑張りましょう！", icon='✅')
