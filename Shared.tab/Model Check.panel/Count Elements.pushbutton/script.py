# -*- coding: utf-8 -*-
"""Count the model elements visible in the active view, grouped by category.

Read-only: makes no changes to the model.
"""
from collections import Counter

from pyrevit import revit, DB, forms, script

doc = revit.doc
view = doc.ActiveView
output = script.get_output()

NON_MODEL_VIEWS = (
    DB.ViewType.DrawingSheet,
    DB.ViewType.Schedule,
    DB.ViewType.PanelSchedule,
    DB.ViewType.Legend,
    DB.ViewType.ProjectBrowser,
    DB.ViewType.SystemBrowser,
)
if view.ViewType in NON_MODEL_VIEWS:
    forms.alert(
        "Open a plan, section, elevation or 3D view first.\n"
        "The active view '{}' doesn't show model elements.".format(view.Name),
        exitscript=True,
    )

elements = (
    DB.FilteredElementCollector(doc, view.Id)
    .WhereElementIsNotElementType()
    .ToElements()
)

counts = Counter()
for el in elements:
    cat = el.Category
    if cat is None or cat.CategoryType != DB.CategoryType.Model:
        continue
    counts[cat.Name] += 1

output.print_md("## Model elements in view: {}".format(view.Name))
rows = [[name, n] for name, n in counts.most_common()]
output.print_table(table_data=rows, columns=["Category", "Count"])
output.print_md("**Total:** {} (view id {})".format(sum(counts.values()), view.Id.Value))
