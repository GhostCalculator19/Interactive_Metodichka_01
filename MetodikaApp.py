from pathlib import Path
import streamlit as st
import Labs_data as data
import viz

BASE_DIR = Path(__file__).resolve().parent

# язык -> (папка с рисунками, расширение скачиваемого файла)
LANGS = {
    "C / C++": ("CC++", "cpp"),
    "Python": ("python", "py"),
    "Mathcad": ("mathcad", "txt"),
}
# номер работы -> интерактивный разбор
DEMOS = {
    "7": viz.bits_demo,
    "9": viz.while_demo,
    "11": lambda: viz.matrix_demo(data.Z0_11),
}
HEADER = """<div style="padding:26px 32px;margin-bottom:24px;border-radius:14px;
background:#10233f;border-bottom:6px solid #f2b705">
<div style="color:#fff;font-size:clamp(28px,4vw,46px);font-weight:800;line-height:1.15">
Интерактивная методичка</div>
<div style="color:#cfe0ff;font-size:18px;margin-top:6px">
CodeLab: от алгоритма до работающей программы</div></div>"""


def sidebar():
    with st.sidebar:
        st.title("📘 Лабораторные работы")
        name = st.radio("Выберите работу:", list(data.LABS))
        st.divider()
        variant = st.selectbox("Номер варианта (1–30):", range(1, 31))
        st.caption("Среды: C / C++ • Python • Mathcad")
        st.divider()
        st.markdown(
            "**Разработчик**\n\nФернандо Массунда Жуниор\n\n"
            "[massundafjnr@tpu.ru](mailto:massundafjnr@tpu.ru)"
        )
    return name, variant


def show_code(name, num, lang, info):
    col_steps, col_code = st.columns([1, 1.3], gap="large")
    with col_steps:
        st.markdown(f"#### Пошаговый алгоритм ({lang})")
        steps = info["steps"]
        progress = st.empty()
        done = sum(
            st.checkbox(f"**{i}.** {step}", key=f"{name}-{lang}-{i}")
            for i, step in enumerate(steps, 1)
        )
        progress.progress(done / len(steps), text=f"Выполнено шагов: {done} из {len(steps)}")
    with col_code:
        st.markdown(f"#### Пример реализации ({lang})")
        st.code(info["code"], language=info["lang_tag"], line_numbers=True)
        st.download_button("Скачать код", info["code"], file_name=f"lab{num}_variant1.{LANGS[lang][1]}")


def show_results(num, lang, info, expected):
    st.subheader(f"📊 Ожидаемые результаты для {lang} (Вариант №1)")
    screen, console, table = st.tabs(
        [f"🖼️ Рисунок ({lang})", f"💻 Вывод программы ({lang})", "📋 Общая эталонная таблица"]
    )
    with screen:
        rel_path = f"images/{LANGS[lang][0]}/lab{num}.png"
        if (BASE_DIR / rel_path).exists():
            st.image(str(BASE_DIR / rel_path), caption=f"Результат выполнения в {lang}", width="stretch")
        else:
            st.info(f"📌 **Место для рисунка ({lang})**\n\nСохраните рисунок как `{rel_path}`.")
    with console:
        if info["console_output"]:
            st.code(info["console_output"], language="text")
        else:
            st.caption("Текстовый вывод для этой среды не задан.")
    with table:
        if expected.get("table"):
            st.caption(expected.get("description", ""))
            st.dataframe(expected["table"], width="stretch", hide_index=True)
        else:
            st.caption("Эталонная таблица для этой работы не задана.")


def show_solution(name, num, lab):
    st.subheader("Методика выполнения (Вариант №1)")
    lang = st.segmented_control(
        "Выберите язык / среду реализации:", list(LANGS), default="C / C++"
    ) or "C / C++"
    info = lab["languages"][lang]

    titles = ["Алгоритм и код", "Интерактивный разбор"]
    if name == data.NAME_11:
        titles.append("Блок-схема")
    tabs = st.tabs(titles)
    with tabs[0]:
        show_code(name, num, lang, info)
    with tabs[1]:
        DEMOS[num]()
    if name == data.NAME_11:
        with tabs[2]:
            st.graphviz_chart(data.FLOW_11)

    st.divider()
    show_results(num, lang, info, lab["expected_output"])


def main():
    st.set_page_config(page_title="Интерактивная методичка", page_icon="📘", layout="wide")
    st.markdown(HEADER, unsafe_allow_html=True)

    name, variant = sidebar()
    lab = data.LABS[name]
    num = name.split("№")[1].split(":")[0]

    st.header(name)
    st.info(f"**Цель работы:** {lab['goal']}")
    st.subheader(f"Задание (Вариант №{variant})")
    st.markdown(lab["common_task"])
    st.success(f"**Условие варианта №{variant}:**\n\n{lab['variants_list'][variant]}")
    st.divider()

    if variant == 1:
        show_solution(name, num, lab)
    else:
        st.warning("📝 **Для самостоятельного выполнения.**")
        st.caption("Подробный разбор, пример кода и эталонные результаты доступны в Варианте №1 в качестве образца.")

    st.divider()
    with st.expander("🎓 Выводы по работе (ориентир для оформления отчёта)", expanded=variant == 1):
        st.markdown(lab["conclusion"])


main()
