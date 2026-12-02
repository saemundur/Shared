from pyrevit import forms, revit

view = revit.active_view

if view is None:
    forms.alert("Open a Revit model and a view first.", title="Active View Info")
else:
    forms.alert(
        "Model: {}\nView: {}\nView type: {}\nView ID: {}".format(
            revit.doc.Title, view.Name, view.ViewType, view.Id.Value
        ),
        title="Active View Info",
    )
