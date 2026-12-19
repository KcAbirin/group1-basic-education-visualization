import chart_page as P
import content as C
import ui

P.header("scatter")
r, py = C.CHARTS["scatter"]["files"][0]
P.pair(r, py, "Elementary cohort survival vs Grade 6 NAT overall, 17 regions, SY 2015–16 and SY 2016–17.")
P.reading("scatter")
P.method_and_code("scatter")
ui.footer()
