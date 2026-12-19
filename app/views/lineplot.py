import chart_page as P
import content as C
import ui

P.header("line")
r, py = C.CHARTS["line"]["files"][0]
P.pair(r, py, "Elementary cohort survival by region, SY 2015–16 to SY 2020–21, by island group.", stacked=True)
P.reading("line")
P.method_and_code("line")
ui.footer()
