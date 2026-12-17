import json
import streamlit as st
from analyzer import analyze_assignment, TECHNIQUES

st.set_page_config(
    page_title="Ödev Pusulası",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Ödev Pusulası")
st.caption("Yapay zekâ destekli akademik ödev analiz asistanı")
st.caption("Yapay zekâ çıktıları orijinal ödev yönergesiyle doğrulanmalıdır.")

with st.sidebar:
    st.header("Analiz Ayarları")

    technique = st.selectbox(
        "Prompt Engineering Tekniği",
        list(TECHNIQUES.keys()),
        index=5
    )

    st.info("Model: Qwen2.5 7B")
    st.success("Yerel yapay zekâ | Ollama")

assignment = st.text_area(
    "Ödev yönergenizi girin",
    placeholder="Hocanızın verdiği ödev yönergesini buraya yapıştırın...",
    height=250
)

if st.button("Ödevi Analiz Et", type="primary"):

    if not assignment.strip():
        st.warning("Lütfen bir ödev yönergesi girin.")

    else:
        st.session_state.pop("result", None)

        try:
            with st.spinner("Ödev yönergesi analiz ediliyor..."):
                result = analyze_assignment(
                    assignment,
                    technique
                )

            st.session_state["result"] = result
            st.session_state["used_technique"] = technique
            st.session_state["analysis_id"] = (
                st.session_state.get("analysis_id", 0) + 1
            )

        except Exception as error:
            st.error(f"Analiz sırasında hata oluştu: {error}")

if "result" in st.session_state:

    result = st.session_state["result"]
    used_technique = st.session_state["used_technique"]

    st.success("Analiz tamamlandı.")
    st.divider()
    st.subheader("Analiz Sonucu")
    st.caption(f"Kullanılan teknik: {used_technique}")

    if used_technique.startswith("Structured Output"):

        data = json.loads(result)

        col1, col2 = st.columns(2)

        col1.metric("Gereksinim Sayısı", len(data["requirements"]))
        col2.metric("Teslim Edilecek Dosya", len(data["deliverables"]))

        st.subheader("Teslim Bilgileri")
        st.info(data["deadline"])
        st.write(f"Teslim yöntemi: {data['submission_method']}")

        sections = {
            "Zorunlu Gereksinimler": "requirements",
            "Teslim Edilecek Dosyalar": "deliverables",
            "Çalışma Planı": "plan",
            "Belirsiz Noktalar": "ambiguities"
        }

        for title, key in sections.items():
            st.subheader(title)

            for item in data[key]:
                st.markdown(f"- {item}")

        st.subheader("Teslim Öncesi Kontrol Listesi")

        for index, item in enumerate(data["checklist"]):
            st.checkbox(
                item,
                key=f"check_{st.session_state['analysis_id']}_{index}"
            )

        with st.expander("Ham JSON Çıktısı"):
            st.json(data)

    else:
        st.markdown(result)

    st.download_button(
        "Analiz Sonucunu İndir",
        data=result,
        file_name=(
            "odev_analizi.json"
            if used_technique.startswith("Structured Output")
            else "odev_analizi.txt"
        )
    )