# -*- coding: utf-8 -*-
'''Count the doors visible in the active view: total and grouped by type.

Read-only: makes no changes to the model.
'''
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
        'Open a plan, section, elevation or 3D view first.\n'
        'The active view \'{}\' doesn\'t show model elements.'.format(view.Name),
        exitscript=True,
    )

doors = (
    DB.FilteredElementCollector(doc, view.Id)
    .OfCategory(DB.BuiltInCategory.OST_Doors)
    .WhereElementIsNotElementType()
    .ToElements()
)

counts = Counter()
for door in doors:
    door_type = doc.GetElement(door.GetTypeId())
    if door_type is None:
        label = '(no type)'
    else:
        label = '{}: {}'.format(door_type.FamilyName, DB.Element.Name.GetValue(door_type))
    counts[label] += 1

output.print_md('## Doors in view: {}'.format(view.Name))
rows = [[name, n] for name, n in sorted(counts.items())]
output.print_table(table_data=rows, columns=['Family: Type', 'Count'])
output.print_md('**Total doors:** {} (view id {})'.format(sum(counts.values()), view.Id.Value))
