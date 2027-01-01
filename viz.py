import math
import pandas as pd
import streamlit as st

def _grid(Z, ci, cj):
    html = "<table class='mx'><tr><th></th>" + "".join(f"<th>j={j}</th>" for j in range(len(Z[0]))) + "</tr>"
    for i, row in enumerate(Z):
        html += f"<tr><th>i={i}</th>"
        for j, x in enumerate(row):
            cls = "cur" if (i, j) == (ci, cj) else "row" if i == ci else ""
            html += f"<td class='{cls}'>{x:g}</td>"
        html += "</tr>"
    st.markdown("""<style>.mx td,.mx th{padding:8px 18px;text-align:center}
    .mx td.row{background:rgba(70,130,230,.18)}.mx td.cur{background:#f2b705;color:#000;font-weight:700}</style>"""
                + html + "</table>", unsafe_allow_html=True)

def _trace(Z):
    B, steps = [], []
    for i, row in enumerate(Z):
        s, cnt, neg = 0, 0, False
        for j, x in enumerate(row):
            neg = neg or x < 0
            note = f"Z[{i}][{j}] = {x:g}: " + ("отрицательный, " if x < 0 else "")
            if x != 0:
                s, cnt = s + x, cnt + 1
                note += "добавляем в сумму."
            else:
                note += "ноль, пропускаем."
            if j == len(row) - 1:
                if neg:
                    B.append(s / cnt)
                    note += f" Конец строки: в строке есть минус, B ← {s:g}/{cnt} = {s/cnt:.3f}."
                else:
                    note += " Конец строки: отрицательных нет, в B ничего не пишем."
            steps.append((i, j, s, cnt, neg, note, list(B)))
    return steps

def matrix_demo(Z0):
    st.caption("Измените числа в таблице и пройдите алгоритм по шагам.")
    df = st.data_editor(pd.DataFrame(Z0, columns=[f"j={j}" for j in range(4)]), key="z")
    Z = df.fillna(0).values.tolist()
    steps = _trace(Z)
    st.session_state.setdefault("step", 1)
    def move(d):
        st.session_state.step = min(len(steps), max(1, st.session_state.step + d))
    a, b, c = st.columns([1, 1, 5])
    a.button("Назад", on_click=move, args=(-1,))
    b.button("Шаг вперёд", on_click=move, args=(1,), type="primary")
    n = c.slider("Шаг", 1, len(steps), key="step")
    i, j, s, cnt, neg, note, B = steps[n - 1]
    left, right = st.columns(2)
    with left:
        _grid(Z, i, j)
    with right:
        for col, (label, val) in zip(st.columns(3), [("s", f"{s:g}"), ("cnt", cnt), ("neg", "да" if neg else "нет")]):
            col.metric(label, val)
        st.info(note)
        st.write("**B =**", ", ".join(f"{x:.3f}" for x in B) or "пока пусто")

def bits_demo():
    x = st.slider("Число (0–255)", 0, 255, 45)
    odd = st.radio("Индекс элемента (с 1)", ["Нечётный", "Чётный"], horizontal=True) == "Нечётный"
    mod = x | 0b10100 if odd else x & ~0b101000 & 255
    sh = (x << 3) & 255 if odd else x >> 2
    rows = [("Исходное", x), ("Биты 2 и 4 → 1" if odd else "Биты 3 и 5 → 0", mod),
            ("Исходное << 3" if odd else "Исходное >> 2", sh)]
    st.dataframe([{"Операция": n, **{f"б{k}": v >> k & 1 for k in range(7, -1, -1)}, "dec": v} for n, v in rows],
                 hide_index=True)

def while_demo():
    a, b = st.slider("Интервал [a, b]", -5.0, 3.0, (-3.0, 0.0), 0.1)
    h = st.select_slider("Шаг h", [0.05, 0.1, 0.2, 0.5], 0.1)
    x, data = a, []
    while x <= b + h / 2:
        if x > -1 + 1e-9:
            y = 1 / ((x + 1) * math.sqrt(x * x + 1))
        else:
            L = math.log(abs(x))
            y = (-L**3 + 1.5 * L**2 + 1.5 * L + 0.75) / (2 * x * x)
        data.append({"x": round(x, 4), "y": y})
        x += h
    st.write(f"Цикл выполнил **{len(data)}** итераций.")
    g, t = st.columns([2, 1])
    g.line_chart(pd.DataFrame(data), x="x", y="y")
    t.dataframe(data, hide_index=True, height=350)
